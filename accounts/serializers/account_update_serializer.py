from accounts.models import AppUser
from rest_framework import serializers

ALL_FIELDS = ['id', 'email', 'name', 'is_active', 'is_superuser', 'is_staff']
WRITE_ONLY_FIELDS = []
READ_ONLY_FIELDS = ['id', 'email']

'''
 access token are valid for a small time like 30 mins. So refresh token is sent to frontend
 and stored securedly in httponly cookies that js can't access. So every time my /cur-user
 fails. I call the refresh to get another access token. Both of the old tokens get blacklisted
 '''

class AccountUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppUser
        fields = ALL_FIELDS
        extra_kwargs = {
            **{field: {'read_only': True} for field in READ_ONLY_FIELDS},
            **{field: {'write_only': True} for field in WRITE_ONLY_FIELDS},
        }
