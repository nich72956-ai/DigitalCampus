from rest_framework.permissions import BasePermission



class IsAdministrator(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.groups.filter(
                name="Administrator"
            ).exists()
        )



class IsSecurityOfficer(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.groups.filter(
                name="Security Officer"
            ).exists()
        )



class IsReceptionist(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.groups.filter(
                name="Receptionist"
            ).exists()
        )
