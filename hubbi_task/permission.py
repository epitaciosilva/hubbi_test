from rest_framework.permissions import BasePermission as DjangoBasePermission


class MethodPermissionMixin(DjangoBasePermission):
    def check_user_group_permissions(self, user, permission):
        return user.groups.filter(permissions__codename=permission).exists()

    def check_user_permissions(self, user, permission):
        return user.user_permissions.filter(codename=permission).exists()

    def check_method_permission(self, request, view):
        """
        - Check if user has permission to access the view method
        """
        user = request.user
        perm = self.method_permissions[request.method]

        # Check if user groups has the permission
        if self.check_user_group_permissions(user, perm):
            return True

        return self.check_user_permissions(user, perm)

    def has_permission(self, request, view):
        return self.check_method_permission(request, view)


class BypassSuperUserMixin:
    def has_permission(self, request, view):
        return request.user.is_superuser or super().has_permission(request, view)

    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view) or super().has_object_permission(request, view, obj)


class BasePermission(BypassSuperUserMixin, MethodPermissionMixin):
    pass
