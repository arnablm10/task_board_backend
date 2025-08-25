from accounts.models import AppUser
from django.utils.timezone import now
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.settings import api_settings as jwt_settings
from rest_framework import serializers

ALL_FIELDS = ['id', 'email', 'name', 'is_active', 'is_superuser', 'is_staff', 'password']
WRITE_ONLY_FIELDS = []
READ_ONLY_FIELDS = ALL_FIELDS

'''

 '''

class AccountSerializer(serializers.ModelSerializer):
    def to_representation(self, instance):
        print("instance", instance)
        result = super().to_representation(instance)
        # if no_access is false or not mentioned, we consider the user to have access. Return. 
        
        if not self.context.get("no_access", None):
            return result
        
        refresh = RefreshToken.for_user(instance)
        access_token = refresh.access_token
        result['access_token'] = str(access_token)
        # pop this refresh_token from the serializer data before sending the response
        result['refresh'] = str(refresh)
        expires_at = now() + jwt_settings.ACCESS_TOKEN_LIFETIME
        result["expires_at"] = expires_at.isoformat()
        return result
    
    class Meta:
        model = AppUser
        fields = ALL_FIELDS
        extra_kwargs = {
            **{field: {'read_only': True} for field in READ_ONLY_FIELDS},
            **{field: {'write_only': True} for field in WRITE_ONLY_FIELDS},
        }


