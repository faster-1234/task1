from rest_framework import serializers

from .models import Workspace


class WorkspaceSerializer(serializers.ModelSerializer):

    created_by = serializers.ReadOnlyField(source='created_by.username')

    class Meta:
        model = Workspace

        fields = [
            'id',
            'name',
            'description',
            'created_by',
            'created_at',
        ]