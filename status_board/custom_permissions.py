from rest_framework import permissions
from rest_framework.exceptions import ValidationError as DRFValidationError
from .models import *

class IsUserEligibleToEditResource(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        model = view.queryset.model
        if model == Project:
            if obj.lead == request.user:
                return True
            raise DRFValidationError({"detail": "Cannot access the project. You are not the owner"})
        
        if model == Task:
            if view.action == "destroy":
                if obj.owner == request.user:
                    return True
                raise DRFValidationError({"detail": "Only Task owner can destroy it."})
            
            if obj.owner == request.user or (obj.assignee and obj.assignee == request.user):
                return True
            raise DRFValidationError({"detail": "Cannot access the task. You are neither the owner nor the assignee"})


        return super().has_object_permission(request, view, obj)