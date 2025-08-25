from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *

# Register your models here.
class ProjectAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    # list_display = [field.name for field in Project._meta.get_fields() if not field.one_to_many]
    list_display = ['id', 'name', 'description', 'members']
    model = Project

    def members(self, obj):
        return " - ".join([member.email for member in obj.members.all()])
    pass

admin.site.register(Project, ProjectAdmin)

class ProjectMembersMappingAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    list_display = [field.name for field in ProjectMembersMapping._meta.get_fields() if not field.many_to_many and not field.one_to_many]
    model = ProjectMembersMapping
    pass

admin.site.register(ProjectMembersMapping, ProjectMembersMappingAdmin)

class TaskAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    list_display = [field.name for field in Task._meta.get_fields() if not field.many_to_many and not field.one_to_many]
    model = Task

admin.site.register(Task, TaskAdmin)