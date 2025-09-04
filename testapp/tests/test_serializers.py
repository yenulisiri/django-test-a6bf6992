from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation, UserProfile
from testapp.serializers import CalculationSerializer, UserSerializer, UserProfileSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.user_profile = UserProfile.objects.create(user=self.user)
    
    def test_serializer_valid_data(self):
        data = {
            'input1': 5.0,
            'input2': 3.0,
            'operator': '+'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
    def test_serializer_invalid_data_division_by_zero(self):
        data = {
            'input1': 10.0,
            'input2': 0.0,
            'operator': '/'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Division by zero is not allowed.", serializer.errors['non_field_errors'])

    def test_user_serializer(self):
        serializer = UserSerializer(instance=self.user)
        expected_data = {
            'id': self.user.id,
            'username': 'testuser',
            'email': 'test@example.com',
            'first_name': '',
            'last_name': ''
        }
        self.assertEqual(serializer.data, expected_data)
    
    def test_userprofile_serializer(self):
        serializer = UserProfileSerializer(instance=self.user_profile)
        expected_data = {
            'user': {
                'id': self.user.id,
                'username': 'testuser',
                'email': 'test@example.com',
                'first_name': '',
                'last_name': ''
            }
        }
        self.assertEqual(serializer.data, expected_data)