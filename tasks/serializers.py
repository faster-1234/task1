from rest_framework import serializers

from .models import Task, TaskComment


class TaskSerializer(serializers.ModelSerializer):

    created_by = serializers.StringRelatedField(
        read_only=True
    )

    class Meta:
        model = Task
        fields = '__all__'


class TaskCommentSerializer(serializers.ModelSerializer):

    author = serializers.StringRelatedField(
        read_only=True
    )

    task = serializers.PrimaryKeyRelatedField(
        read_only=True
    )

    class Meta:

        model = TaskComment

        fields = '__all__'