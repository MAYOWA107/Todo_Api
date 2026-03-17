from rest_framework import serializers
from .models import CustomUser, OtpToken
from django.contrib.auth import get_user_model
from rest_framework.validators import ValidationError

from django.utils import timezone

User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8, style={
        'input_type': 'password'
    })
    confirm_password = serializers.CharField(write_only=True, min_length=8, style={
        'input_type': 'password'
    })

    class Meta:
        model = CustomUser
        fields = ['email', 'username', 'password', 'confirm_password',  'date_of_birth', 'phone_number']

    def validate(self, attrs):
        email_exist = User.objects.filter(email=attrs['email']).exists()

        if email_exist:
            raise ValidationError('Error occured!! Email already exist')
        elif attrs['password'] != attrs['confirm_password']:
            raise ValidationError('Error occured!! Passwords do not match.')
        
        return attrs


    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username= validated_data['username'], 
            password= validated_data['password'],
            date_of_birth= validated_data['date_of_birth'],
            phone_number = validated_data['phone_number']   
        )
        return user


class VerifyOtpSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp_code = serializers.CharField(max_length=6)

    def validate(self, attrs):
        email = attrs['email']
        otp_code = attrs['otp_code']

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError('This user does not exist')
        
        try:
            otp = OtpToken.objects.filter(user=user).latest('otp_created_at')
        except OtpToken.DoesNotExist:
            raise serializers.ValidationError('Otp code does not exist!! Please use valid otp ode.')
        
        if otp.otp_code != otp_code:
            raise serializers.ValidationError('Invalid otp code!!')

        if otp.otp_expires_at < timezone.now():
            raise serializers.ValidationError('Otp code has already exired!')
        attrs['user'] = user
        return attrs
    
