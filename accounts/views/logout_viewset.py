from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from django.contrib.auth import logout
from rest_framework import permissions, status
from rest_framework_simplejwt.tokens import RefreshToken
from django.db import transaction
from django.utils.decorators import method_decorator

from django.views.decorators.csrf import csrf_exempt


# @method_decorator(csrf_exempt, name='dispatch')
class LogoutViewSet(ViewSet):
    permission_classes = (permissions.IsAuthenticated, )

    @transaction.atomic
    # @csrf_exempt
    def create(self, request):
        # for session based authentication using cookies.
        # logout(request)
        print("Logout")

        refresh_token = request.COOKIES.get("refresh")
        
        if refresh_token:
            # getting the object
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except:
                response = Response({"detail": "Token is invalid or already blacklisted."}, status=status.HTTP_400_BAD_REQUEST)
                response.delete_cookie("refresh")
                return response

        response = Response({"detail": "Logged out successfully."}, status=status.HTTP_200_OK)
        # removes the refresh token from the credentials from the client
        response.delete_cookie("refresh")  
        return response