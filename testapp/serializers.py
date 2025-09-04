from rest_framework import serializers
from .models import Calculation, UserProfile
from django.contrib.auth.models import User

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operator', 'result']
        read_only_fields = ['id', 'result']

    def validate(self, data):
        if data['operator'] == '/' and data['input2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = UserProfile
        fields = ['user']
        read_only_fields = ['user']