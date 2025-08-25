from rest_framework.decorators import action
from django.utils.decorators import method_decorator
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from django.db import transaction, IntegrityError
from status_board.models import Project, ProjectMembersMapping
from status_board.serializers import ProjectSerializer
from rest_framework.exceptions import ValidationError as DRFValidationError
from status_board.custom_permissions import IsUserEligibleToEditResource

@method_decorator(transaction.atomic, name='dispatch')
class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = (permissions.IsAuthenticated, )
    # http_method_names = ['patch']

    def get_permissions(self):
        base_perms = super().get_permissions()
        if self.action in ['update', 'partial_update', 'destroy']:
                # Add extra permission on top
                extra_perms = [IsUserEligibleToEditResource()]  # your custom permission
                return base_perms + extra_perms
        return base_perms
            

    # @transaction.atomic
    # def partial_update(self, request, *args, **kwargs):
    #     return super().partial_update(request, *args, **kwargs)

    def list(self, request, *args, **kwargs):
        serializer = self.get_serializer(request.user.projects.all(), many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        print("Creating project")
        project_dict = super().create(request, *args, **kwargs).data
        print("Saved proj ",project_dict)

        ProjectMembersMapping.objects.create(
            project=self.get_queryset().get(id=project_dict['id']),
            member=request.user,
            is_owner=True
        )

        serializer = self.get_serializer(request.user.projects.all(), many=True)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


    
    @transaction.atomic
    @action(methods=['post'], detail=False, url_path='join')
    def join_project(self, request):
        invite_code = request.data.get("invite_code", None)

        if not invite_code:
            raise DRFValidationError({"detail": "Missing invite code"})
        
        try:
            project_obj = self.get_queryset().get(invite_code__exact=invite_code)
        except Project.DoesNotExist:
            raise DRFValidationError({"detail": "Invalid Invite Code"})
        
        try:
            ProjectMembersMapping.objects.create(
                project = project_obj, 
                member = request.user, 
            )
        except IntegrityError as err:
            raise DRFValidationError({"detail": "Already a part of the project"})
        
        serializer = self.get_serializer(request.user.projects.all(), many=True)
            

        return Response(serializer.data, status=status.HTTP_200_OK)