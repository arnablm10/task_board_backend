from rest_framework import permissions, status, views
from rest_framework.response import Response
from accounts.serializers import AccountSerializer
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache

class LoggedInUser(views.APIView):
    permission_classes = (permissions.IsAuthenticated, )
    http_method_names = ['get']

    @method_decorator(never_cache)
    def get(self, request):
        serializer = AccountSerializer(request.user)        
        return Response(serializer.data, status=status.HTTP_200_OK)
