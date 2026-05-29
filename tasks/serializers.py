from rest_framework import serializers
from django.contrib.auth.models import User

from workspaces.models import WorkspaceMember
from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    created_by = serializers.StringRelatedField(
        read_only=True
    )

    assigned_to = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = Task
        fields = '__all__'

    def validate(self, data):

        workspace = self.instance.workspace if self.instance else data.get('workspace')

        assigned_to = data.get('assigned_to')

        if assigned_to:

            is_member = WorkspaceMember.objects.filter(
                workspace=workspace,
                user=assigned_to
            ).exists()

            if not is_member:

                raise serializers.ValidationError({
                    'assigned_to': 'User is not a member of this workspace'
                })

        return data