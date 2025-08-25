from accounts.models import AppUser
from accounts.serializers import AccountSerializer
from django.db import transaction
from django.contrib.auth import authenticate
from email_validator import validate_email, EmailNotValidError
from rest_framework.exceptions import ValidationError as DRFValidationError
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from django.utils.timezone import now
from accounts.utils import set_refresh_token_cookie

class LoginViewSet(viewsets.ModelViewSet):
    queryset = AppUser.objects.all()
    serializer_class = AccountSerializer
    permission_classes = (permissions.AllowAny, )
    http_method_names = ['post']

    @transaction.atomic
    def create(self, request):
        email = request.data.get("email", None)
        password = request.data.get("password", None)

        if not email or not password:
            # returns a 404 bad req
            raise DRFValidationError({"detail": "Missing parameter"})
        
        if not isinstance(email, str):
            raise DRFValidationError({"detail": "Enter a valid email Id"})
        
        email = email.strip().lower()

        try:
            validate_email(email)
        except EmailNotValidError as e:
            raise DRFValidationError({"detail": "Enter a valid email Id"})
        
        user = authenticate(request, email=email, password=password)

        if not user:
            return Response({"detail": "Invalid Email or password."}, status=status.HTTP_401_UNAUTHORIZED)
        

        user.last_login = now()
        user.save()
        
        
        serializer_data = self.get_serializer(user, context = {'no_access': True}).data
        refresh_token = serializer_data["refresh"]
        serializer_data.pop("refresh")
        
        response = Response(serializer_data, status=status.HTTP_200_OK)
        set_refresh_token_cookie(response, refresh_token)
        return response