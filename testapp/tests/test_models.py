from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation, UserProfile

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.user_profile = UserProfile.objects.create(user=self.user)
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=5.0,
            input2=3.0,
            operator='+',
            result=8.0,
            user=self.user
        )
        self.assertEqual(calculation.input1, 5.0)
        self.assertEqual(calculation.input2, 3.0)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 8.0)
        self.assertEqual(calculation.user, self.user)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_str_method(self):
        calculation = Calculation.objects.create(
            input1=2.5,
            input2=4.2,
            operator='*',
            result=10.5,
            user=self.user
        )
        self.assertEqual(str(calculation), '2.5 * 4.2 = 10.5')
        
    def test_model_validation(self):
        pass
        
    def test_model_methods(self):
        pass