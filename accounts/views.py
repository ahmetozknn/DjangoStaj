from rest_framework import generics, permissions, status
from .models import User
from .serializers import RegisterSerializer, ProfileSerializer
from django.contrib.auth import logout
from django.shortcuts import redirect, render
from rest_framework.decorators import api_view
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import login
from rest_framework.response import Response
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import ProfileSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class ProfileView(generics.RetrieveAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

def logout_view(request):
    logout(request)
    return redirect('register_page')  

def register_page(request):
    return render(request, 'account/register.html')

@api_view(['POST'])
def register_api(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Kayıt başarılı"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def login_view(request):
    return render(request, 'account/login.html')


def profile_page(request):
    return render(request, 'account/profile.html')

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def jwt_session_login(request):

    login(request, request.user)
    return Response({"detail": "Session opened"})



@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    user = request.user
    serializer = ProfileSerializer(user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Profil güncellendi.'})
    return Response(serializer.errors, status=400)