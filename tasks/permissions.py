from rest_framework.permissions import BasePermission


class IsWorkspaceMember(BasePermission):

    def has_object_permission(self, request, view, obj):

        return obj.workspace.members.filter(
            user=request.user
        ).exists()


class CanEditTask(BasePermission):

    def has_object_permission(self, request, view, obj):

        membership = obj.workspace.members.filter(
            user=request.user
        ).first()

        if not membership:
            return False

        if membership.role in ['OWNER', 'ADMIN']:
            return True

        if obj.assigned_to == request.user:
            return True

        return False