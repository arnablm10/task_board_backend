from rest_framework import serializers
from accounts.models import AppUser

ALL_FIELDS = ["email", "password"]
WRITE_ONLY_FIELDS = ALL_FIELDS
READ_ONLY_FIELDS = []
class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppUser
        fields = ALL_FIELDS
        extra_kwargs = {
            **{field: {'read_only': True} for field in READ_ONLY_FIELDS},
            **{field: {'write_only': True} for field in WRITE_ONLY_FIELDS},
        }