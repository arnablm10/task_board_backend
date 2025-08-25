from django.db import models
from accounts.models import AppUser
from enum import Enum
import uuid
import secrets
import string

class Project(models.Model):
    members = models.ManyToManyField(AppUser, through='ProjectMembersMapping', related_name='projects')
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=50, unique=True)
    description = models.CharField(max_length=200, blank=True)
    deadline = models.DateField(blank=True, null=True)
    invite_code = models.CharField(max_length=12, unique=True, blank=True)

    @property
    def lead(self):
        try:
            return self.project_member_mapping.get(is_owner=True).member
        except:
            raise Exception
        
    class Meta:
        db_table = "project"
        verbose_name = "Project"
        verbose_name_plural = "Projects"

    def __str__(self):
        return f"{self.name}"
    
    def save(self, *args, **kwargs):
        if not self.invite_code:
            self.invite_code = self.generate_invite_code()
        super().save(*args, **kwargs)

    def generate_invite_code(self):
        chars = string.ascii_uppercase + string.digits
        while True:
            code = ''.join(secrets.choice(chars) for _ in range(10))
            if not Project.objects.filter(invite_code=code).exists():
                return code

    def refresh_invite_code(self):
        self.generate_invite_code()
        self.save()


class ProjectMemberType(Enum):
    OWNER = "OWNER"
    MEMBER = "MEMBER"

class ProjectMembersMapping(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, related_name="project_member_mapping", on_delete=models.CASCADE)
    member = models.ForeignKey(AppUser, related_name="user_project_mapping", on_delete=models.CASCADE)
    is_owner = models.BooleanField(default=False)

    @property
    def member_type(self):
        return ProjectMemberType.OWNER if self.is_owner else ProjectMemberType.MEMBER
    
    class Meta:
        db_table = 'project_members_mapping'
        verbose_name = 'ProjectMembersMapping'
        verbose_name_plural = 'ProjectMembersMappings'
        constraints = [
            models.UniqueConstraint(fields=['project', 'member'], name='unique_project_member')
        ]

    def __str__(self):
        return f"{self.project}--{self.member}"
    

class Task(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, related_name="project_tasks", on_delete=models.CASCADE)
    owner = models.ForeignKey(AppUser, related_name="owned_tasks", on_delete=models.CASCADE)
    assignee = models.ForeignKey(AppUser, related_name="assigned_tasks", on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=50, unique=True)
    description = models.CharField(max_length=200, blank=True)
    deadline = models.DateField(blank=True, null=True)

    class Meta:
        db_table = "task"
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

    def __str__(self):
        return f"{self.name}--{self.project}"

