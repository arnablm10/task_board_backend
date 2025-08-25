from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *

# Register your models here.
class AppUserAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    list_display = [field.name for field in AppUser._meta.get_fields() if not field.many_to_many and not field.one_to_many]
    pass

admin.site.register(AppUser, AppUserAdmin)