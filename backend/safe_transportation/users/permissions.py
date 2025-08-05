from rest_framework import permissions

class IsDriver(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'driver'

class IsAuthority(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'authority'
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

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'admin'
