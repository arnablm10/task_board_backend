
from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.utils import timezone
import uuid


class AppUserManager(BaseUserManager):
    """Custom user manager where email is the unique identifier for auth"""

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        if not password:
            raise ValueError("The password must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)
    


class AppUser(AbstractUser):
    """Custom User model extending Django's AbstractUser"""
    
    # Use UUID as primary key instead of auto-incrementing integer
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Remove username field and use email as the unique identifier
    username = None
    
    # User personal information
    name = models.CharField(max_length=50, blank=True)
    email = models.EmailField(unique=True)
    
    # Additional important user fields
    is_active = models.BooleanField(default=False)

    # Soft delete
    is_deleted = models.BooleanField(default=False) 
    deleted_at = models.DateTimeField(blank=True, null=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = AppUserManager()

    
    # Email is unique identifier for authentication
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    class Meta:
        db_table = 'appusers'
        verbose_name = 'AppUser'
        verbose_name_plural = 'AppUsers'
    
    def __str__(self):
        return f"{self.name} ({self.email})"
    
    def is_account_active(self):
        """Check if account is active"""
        if not self.is_active or self.is_deleted:
            return False
        return True
    
    # def can_login(self):
    #     """Check if user can login (approved or not deleted)"""
    #     if not self.is_account_active():
    #         return False
    #     if not self.is_active:
    #         return False
    #     return True
    
    def soft_delete(self, reason=""):
        """Soft delete the user account 
        (We may need this if we decide to create a manager dashboard to manage users instead of using the Django admin.)"""
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=['is_deleted', 'deleted_at'])





