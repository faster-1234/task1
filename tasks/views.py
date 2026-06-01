from activities.models import ActivityLog
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Task, TaskComment
from .serializers import TaskSerializer, TaskCommentSerializer
from .permissions import CanEditTask


class TaskListCreateView(generics.ListCreateAPIView):

    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Task.objects.filter(
            workspace__members__user=self.request.user
        )

        # Filters
        status_param = self.request.query_params.get('status')
        priority_param = self.request.query_params.get('priority')
        assigned_to = self.request.query_params.get('assigned_to')
        search = self.request.query_params.get('search')
        ordering = self.request.query_params.get('ordering')

        if status_param:
            queryset = queryset.filter(status=status_param)

        if priority_param:
            queryset = queryset.filter(priority=priority_param)

        if assigned_to:
            queryset = queryset.filter(assigned_to=assigned_to)

        if search:
            queryset = queryset.filter(title__icontains=search)

        if ordering:
            queryset = queryset.order_by(ordering)

        return queryset

    def perform_create(self, serializer):
        task = serializer.save(created_by=self.request.user)
        ActivityLog.objects.create(
        user=self.request.user,
        action='TASK_CREATED',
        workspace=task.workspace,
        detail=f'Task "{task.title}" created'
    )


class TaskRetrieveUpdateDestroyView(
    generics.RetrieveUpdateDestroyAPIView
):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, CanEditTask]
    queryset = Task.objects.all()


class TaskCommentListCreateView(
    generics.ListCreateAPIView
):
    serializer_class = TaskCommentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        task_id = self.kwargs['task_id']
        return TaskComment.objects.filter(task_id=task_id)

    def perform_create(self, serializer):
        task_id = self.kwargs['task_id']
        task = Task.objects.get(id=task_id)
        comment = serializer.save(
        author=self.request.user,
        task=task
    )
        ActivityLog.objects.create(
            user=self.request.user,
            action='COMMENT_ADDED',
            workspace=task.workspace,
            detail=f'Comment added on task "{task.title}"'
     )