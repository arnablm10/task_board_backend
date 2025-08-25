from status_board.models import Project
from rest_framework import serializers

# ALL_FIELDS = ['id', 'email', 'name', 'is_active', 'is_superuser', 'is_staff']



class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = "__all__"
        # extra_kwargs = {
        #     **{field: {'read_only': True} for field in READ_ONLY_FIELDS},
        #     **{field: {'write_only': True} for field in WRITE_ONLY_FIELDS},
        # }
