from rest_framework import permissions


class EstValidateurOuAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if not hasattr(request.user, 'profil'):
            return False
        return request.user.profil.role in ['VALIDATEUR', 'ADMINISTRATEUR']


class EstAuthentifie(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated