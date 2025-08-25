from rest_framework import viewsets
from django.utils.decorators import method_decorator
from rest_framework import permissions
from django.db import transaction
from accounts.models import AppUser
from accounts.serializers import AccountUpdateSerializer

@method_decorator(transaction.atomic, name='dispatch')
class AccountViewSet(viewsets.ModelViewSet):
    queryset = AppUser.objects.all()
    serializer_class = AccountUpdateSerializer
    permission_classes = (permissions.IsAuthenticated, )
    http_method_names = ['patch']

    # @transaction.atomic
    # def partial_update(self, request, *args, **kwargs):
    #     return super().partial_update(request, *args, **kwargs)