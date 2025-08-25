from django.utils.http import urlsafe_base64_encode
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.utils.encoding import force_bytes
from decouple import config
from accounts.serializers import SignupSerializer
from rest_framework.exceptions import ValidationError as DRFValidationError
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import IntegrityError


from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from accounts.models import AppUser

class SignupViewSet(viewsets.ModelViewSet):
    permission_classes = (permissions.AllowAny, )
    queryset = AppUser.objects.all()
    serializer_class = SignupSerializer
    http_method_names = ['post']
    
    def create(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        # doing backend verification in case the frontend is bypassed
        if not email or not password:
            # returns a 404 bad req

            raise DRFValidationError({"detail": "Missing parameter"})
        
        try:
            validate_password(password)
        except DjangoValidationError as err:
            print("HELLO1")

            raise DRFValidationError({"detail": err.messages})
        
        try:
            user = AppUser.objects.create(email=email)
        except IntegrityError as err:
            raise DRFValidationError({"detail": "Email already exists"})
        
        user.set_password(password)
        user.is_active = True
        user.save()

        return Response({"detail": f"Account with email {email} successfully created !"}, status=status.HTTP_201_CREATED)



        


        
