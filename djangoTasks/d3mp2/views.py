from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_api_key.models import APIKey


class GenerateAPIKeyView(APIView):
    permission_classes = [IsAuthenticated]  # Overrides global HasAPIKey

    def post(self, request):
        api_key, key = APIKey.objects.create_key(name=f"{request.user.username}-key")
        return Response({
            "api_key": key
        })


from rest_framework.permissions import IsAuthenticated
from .permissions import IsEditor


class EditorOnlyView(APIView):
    permission_classes = [IsAuthenticated, IsEditor]

    def get(self, request):
        return Response({"message": "Welcome, Editor!"})



class TestAuthView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"message": "You are authenticated"})
