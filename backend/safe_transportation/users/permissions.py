# users/permissions.py
from rest_framework.permissions import BasePermission

class IsDriver(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'driver'

class IsAuthority(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'authority'

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'
