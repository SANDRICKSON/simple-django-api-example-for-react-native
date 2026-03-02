# accounts/views.py
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, LoginSerializer
from .models import CustomUser
import logging

logger = logging.getLogger(__name__)


class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        try:
            logger.info(f"Received registration data: {request.data}")

            serializer = self.get_serializer(data=request.data)

            # თუ ვალიდაცია ვერ გაიარა, დეტალური შეცდომის ჩვენება
            if not serializer.is_valid():
                logger.error(f"Validation errors: {serializer.errors}")
                return Response({
                    'success': False,
                    'errors': serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)

            # მომხმარებლის შენახვა
            user = serializer.save()
            logger.info(f"User created successfully: {user.username}")

            # JWT ტოკენების გენერაცია
            refresh = RefreshToken.for_user(user)

            return Response({
                'success': True,
                'message': 'რეგისტრაცია წარმატებით დასრულდა',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'first_name': user.first_name,
                },
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return Response({
                'success': False,
                'message': 'სერვერის შეცდომა',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            logger.info(f"Login attempt for username: {request.data.get('username')}")

            serializer = self.get_serializer(data=request.data)

            if not serializer.is_valid():
                logger.error(f"Login validation errors: {serializer.errors}")
                return Response({
                    'success': False,
                    'errors': serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)

            user = serializer.validated_data
            refresh = RefreshToken.for_user(user)

            return Response({
                'success': True,
                'message': 'წარმატებით შესვლა',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'first_name': user.first_name,
                },
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            }, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error(f"Login error: {str(e)}")
            return Response({
                'success': False,
                'message': 'სერვერის შეცდომა'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)