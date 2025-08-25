from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework.response import Response
from rest_framework import status
from accounts.models import AppUser
from accounts.serializers import AccountSerializer
from django.utils.timezone import now
from rest_framework_simplejwt.settings import api_settings as jwt_settings
from accounts.utils import set_refresh_token_cookie

class CookieTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        # get the refresh_token sent via cookies to refresh the access_token
        refresh_token = request.COOKIES.get('refresh')

        if not refresh_token:
            return Response({'detail': 'Refresh token missing'}, status=status.HTTP_401_UNAUTHORIZED)

        serializer = TokenRefreshSerializer(data={'refresh': refresh_token})
        try:
            serializer.is_valid(raise_exception=True)
        except TokenError as e:
            response = Response({'detail': 'Refresh token expired or invalid'}, status=status.HTTP_401_UNAUTHORIZED)
            response.delete_cookie('refresh')
            return response

        val_data = serializer.validated_data
        # don't let the js code access the refresh token from the response. It's very sensitive
        # val_data.pop('refresh', None)
        access = val_data.get('access')

        # Decode access token to get user
        token = AccessToken(access)
        user_id = token['user_id']
        user = AppUser.objects.get(id=user_id)
        user_data = AccountSerializer(user).data
        refresh_token = val_data.get('refresh', None)
        val_data = {
            "access_token": str(access),
            "expires_at": (now() + jwt_settings.ACCESS_TOKEN_LIFETIME).isoformat(),
            **user_data
            }
        response = Response(val_data, status=status.HTTP_200_OK)
        set_refresh_token_cookie(response, refresh_token)
        return response
    
