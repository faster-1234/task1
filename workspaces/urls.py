from django.urls import path

from .views import (
    WorkspaceListCreateView,
    InviteMemberView,
    RemoveMemberView
)

urlpatterns = [

    path(
        '',
        WorkspaceListCreateView.as_view(),
        name='workspace-list-create'
    ),

    path(
        '<int:workspace_id>/invite/',
        InviteMemberView.as_view(),
        name='invite-member'
    ),

    path(
        '<int:workspace_id>/members/<int:user_id>/remove/',
        RemoveMemberView.as_view(),
        name='remove-member'
    ),
]