from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Workspace, WorkspaceMember
from .serializers import WorkspaceSerializer


def is_workspace_admin(user, workspace):
    return WorkspaceMember.objects.filter(
        workspace=workspace,
        user=user,
        role='ADMIN'
    ).exists()


class WorkspaceListCreateView(generics.ListCreateAPIView):

    serializer_class = WorkspaceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Workspace.objects.filter(
            members__user=self.request.user
        ).distinct()

    def perform_create(self, serializer):
        workspace = serializer.save(
            created_by=self.request.user
        )
        WorkspaceMember.objects.create(
            workspace=workspace,
            user=self.request.user,
            role='ADMIN'
        )


class InviteMemberView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, workspace_id):

        workspace = get_object_or_404(
            Workspace,
            id=workspace_id
        )

        if not is_workspace_admin(request.user, workspace):
            return Response(
                {'error': 'Only admins can invite members'},
                status=status.HTTP_403_FORBIDDEN
            )

        username = request.data.get('username')
        role = request.data.get('role', 'MEMBER')

        user_to_invite = get_object_or_404(
            User,
            username=username
        )

        if WorkspaceMember.objects.filter(
            workspace=workspace,
            user=user_to_invite
        ).exists():
            return Response(
                {'error': 'User already a member'},
                status=status.HTTP_400_BAD_REQUEST
            )

        WorkspaceMember.objects.create(
            workspace=workspace,
            user=user_to_invite,
            role=role
        )

        return Response({
            'message': 'Member invited successfully'
        })


class RemoveMemberView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, workspace_id, user_id):

        try:
            workspace = Workspace.objects.get(id=workspace_id)
        except Workspace.DoesNotExist:
            return Response(
                {"detail": "Workspace not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            requester = WorkspaceMember.objects.get(
                workspace=workspace,
                user=request.user
            )
        except WorkspaceMember.DoesNotExist:
            return Response(
                {"detail": "You are not a member of this workspace."},
                status=status.HTTP_403_FORBIDDEN
            )

        if requester.role != 'ADMIN':
            return Response(
                {"detail": "Only admins can remove members."},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            member = WorkspaceMember.objects.get(
                workspace=workspace,
                user_id=user_id
            )
            member.delete()

            from activities.models import ActivityLog
            ActivityLog.objects.create(
                user=request.user,
                action='MEMBER_REMOVED',
                workspace=workspace,
                detail=f'Member (user id {user_id}) removed from workspace'
            )

            return Response(
                {"detail": "Member removed successfully."},
                status=status.HTTP_200_OK
            )
        except WorkspaceMember.DoesNotExist:
            return Response(
                {"detail": "Member not found in workspace."},
                status=status.HTTP_404_NOT_FOUND
            )