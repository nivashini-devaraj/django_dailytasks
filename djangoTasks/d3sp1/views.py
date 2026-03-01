from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny

from rest_framework import status
from d3sp1.serializers import UserSerializer
# User Registration View
class RegisterUserView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user=user)
            return Response({'token': token.key}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# Protected API View (Requires Authentication)
class ProtectedView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        return Response({'message': 'You are authenticated!'},status=status.HTTP_200_OK)