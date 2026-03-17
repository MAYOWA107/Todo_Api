from django.shortcuts import render
from .models import OtpToken, CustomUser
from .serializers import UserRegistrationSerializer, VerifyOtpSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status




@api_view(['POST'])
def signup(request):
    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response({
            'message': 'User created successfully! An otp was sent to your email'
        }, status= status.HTTP_200_OK)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def verify_otp(request):
    serializer = VerifyOtpSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.validated_data['user']
        user.is_active = True
        user.save()

        return Response(
            {'message': 'Account created successfully'},
            status=status.HTTP_200_OK
        )
    return Response (serializer.errors, status=status.HTTP_400_BAD_REQUEST)

