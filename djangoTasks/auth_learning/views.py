from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated

from rest_framework.views import APIView
from rest_framework.authtoken.models import Token

from rest_framework.authentication import TokenAuthentication
from django.contrib.auth import authenticate 

from oauth2_provider.contrib.rest_framework import OAuth2Authentication 

@api_view(['GET'])
def session_protected_api(request):
    return Response({
        "message": "You are authenticated via session!",
        "user": request.user.username
    })

@api_view(['GET'])
@authentication_classes([BasicAuthentication])
@permission_classes([IsAuthenticated])
def basic_auth_api(request):
    return Response({
        "message": "You are authenticated via Basic Authentication",
        "user": request.user.username
    })

@login_required
def session_entry(request):
    return redirect('/auth-learning/api/session/')


from django.shortcuts import render

def auth_dashboard(request):
    return render(request, 'auth_learning/dashboard.html')



class TokenLoginAPIView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if not user:
            return Response({"error": "Invalid credentials"}, status=400)

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            "token": token.key
        })


class TokenProtectedAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "message": "Token Authentication successful",
            "user": request.user.username
        })
    
class JWTProtectedAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "message": "JWT Authentication successful",
            "user": request.user.username
        })
    
class OAuth2ProtectedAPIView(APIView):
    authentication_classes = [OAuth2Authentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "message": "OAuth2 Authentication successful",
            "user": request.user.username
        })