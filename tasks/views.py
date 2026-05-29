from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Task
from .serializers import TaskSerializer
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

        # Search
        search = self.request.query_params.get('search')

        # Ordering
        ordering = self.request.query_params.get('ordering')

        # Apply filters
        if status_param:
            queryset = queryset.filter(status=status_param)

        if priority_param:
            queryset = queryset.filter(priority=priority_param)

        if assigned_to:
            queryset = queryset.filter(assigned_to=assigned_to)

        # Search by title
        if search:
            queryset = queryset.filter(
                title__icontains=search
            )

        # Ordering
        if ordering:
            queryset = queryset.order_by(ordering)

        return queryset

    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )


class TaskRetrieveUpdateDestroyView(
    generics.RetrieveUpdateDestroyAPIView
):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
        CanEditTask
    ]

    queryset = Task.objects.all()