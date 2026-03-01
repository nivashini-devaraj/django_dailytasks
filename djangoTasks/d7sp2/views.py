from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from rest_framework import generics, permissions
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import UserSerializer


# Template Views (CRUD UI)

def app_home(request):
    return render(request, "d7sp2/app_home.html")


def user_list(request):
    users = User.objects.all()
    return render(request, "d7sp2/user_list.html", {"users": users})


def user_create(request):
    if request.method == "POST":
        user = User.objects.create_user(
            username=request.POST["username"],
            email=request.POST["email"],
            password=request.POST["password"],
        )
        Token.objects.create(user=user)
        return redirect("user_list")
    return render(request, "d7sp2/user_form.html")


def user_update(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == "POST":
        user.username = request.POST["username"]
        user.email = request.POST["email"]
        if request.POST["password"]:
            user.set_password(request.POST["password"])
        user.save()
        return redirect("user_list")
    return render(request, "d7sp2/user_form.html", {"user_obj": user})


def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect("user_list")


# API Views

class RegisterUserAPI(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


class UserDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class ObtainAuthTokenAPI(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        from django.contrib.auth import authenticate

        user = authenticate(
            username=request.data.get("username"),
            password=request.data.get("password")
        )

        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({"token": token.key})
        return Response({"error": "Invalid Credentials"}, status=400)