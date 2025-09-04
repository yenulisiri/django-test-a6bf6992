from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation, UserProfile

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.user_profile = UserProfile.objects.create(user=self.user)
        self.client.force_authenticate(user=self.user)

    def test_get_calculations_endpoint(self):
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0) # No calculations yet

        Calculation.objects.create(input1=5.0, input2=3.0, operator='+', result=8.0, user=self.user)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_post_calculations_endpoint_addition(self):
        url = reverse('calculation-list')
        data = {
            'input1': 5.0,
            'input2': 3.0,
            'operator': '+'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['input1'], 5.0)
        self.assertEqual(response.data['input2'], 3.0)
        self.assertEqual(response.data['operator'], '+')
        self.assertEqual(response.data['result'], 8.0)

    def test_post_calculations_endpoint_division_by_zero(self):
        url = reverse('calculation-list')
        data = {
            'input1': 10.0,
            'input2': 0.0,
            'operator': '/'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Division by zero')

    def test_get_calculation_detail_endpoint(self):
        calculation = Calculation.objects.create(input1=2.5, input2=4.2, operator='*', result=10.5, user=self.user)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input1'], 2.5)
        self.assertEqual(response.data['input2'], 4.2)
        self.assertEqual(response.data['operator'], '*')
        self.assertEqual(response.data['result'], 10.5)

    def test_get_calculation_detail_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_calculation_endpoint(self):
        calculation = Calculation.objects.create(input1=2.5, input2=4.2, operator='*', result=10.5, user=self.user)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_put_calculation_endpoint(self):
        calculation = Calculation.objects.create(input1=2.0, input2=2.0, operator='+', result=4.0, user=self.user)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {
            'input1': 2.5,
            'input2': 4.2,
            'operator': '*'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input1'], 2.5)
        self.assertEqual(response.data['input2'], 4.2)
        self.assertEqual(response.data['operator'], '*')
        self.assertEqual(response.data['result'], 10.5)

    def test_put_calculation_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        data = {
            'input1': 2.5,
            'input2': 4.2,
            'operator': '*'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_userprofile_endpoint(self):
      url = reverse('user-profile')
      response = self.client.get(url)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['user']['username'], 'testuser')