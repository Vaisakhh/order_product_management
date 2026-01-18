from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from .serializers import RegisterSerializer, LoginSerializer, AdminRegisterSerializer, CustomerSerializer
from rest_framework.generics import ListAPIView
from .models import User
from .permissions import IsAdmin



# Create your views here.

class RegisterView(APIView):
    
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "User registered successfully"},
            status=status.HTTP_201_CREATED
        )



class LoginView(APIView):
    
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)




class UserManagementView(ListAPIView):
    
    serializer_class = CustomerSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return User.objects.filter(role="CUSTOMER")






class AdminCreateView(APIView):
    """
    Admin-only endpoint to create another admin.
    """
    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request):
        serializer = AdminRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"message": "Admin created successfully"},
            status=status.HTTP_201_CREATED
        )