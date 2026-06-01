from django.urls import path

from .views import (
    TaskCommentListCreateView,
    TaskListCreateView,
    TaskRetrieveUpdateDestroyView
)

urlpatterns = [

    path(
        '',
        TaskListCreateView.as_view(),
        name='task-list-create'
    ),

    path(
        '<int:pk>/',
        TaskRetrieveUpdateDestroyView.as_view(),
        name='task-detail'
    ),

    path(
        '<int:task_id>/comments/',
        TaskCommentListCreateView.as_view(),
        name='task-comments'
    ),
]