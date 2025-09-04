from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation, UserProfile
from .serializers import CalculationSerializer, UserSerializer, UserProfileSerializer
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated

class CalculationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            input1 = serializer.validated_data['input1']
            input2 = serializer.validated_data['input2']
            operator = serializer.validated_data['operator']

            try:
                if operator == '+':
                    result = input1 + input2
                elif operator == '-':
                    result = input1 - input2
                elif operator == '*':
                    result = input1 * input2
                elif operator == '/':
                    result = input1 / input2
                else:
                    return Response({'error': 'Invalid operator'}, status=status.HTTP_400_BAD_REQUEST)

                calculation = Calculation(input1=input1, input2=input2, operator=operator, result=result, user=request.user)
                calculation.save()

                serializer = CalculationSerializer(calculation)
                return Response(serializer.data, status=status.HTTP_201_CREATED)

            except ZeroDivisionError:
                return Response({'error': 'Division by zero'}, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        calculations = Calculation.objects.filter(user=request.user)
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        try:
            return Calculation.objects.get(pk=pk, user=user)
        except Calculation.DoesNotExist:
            return None

    def get(self, request, pk):
        calculation = self.get_object(pk, request.user)
        if calculation is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def delete(self, request, pk):
        calculation = self.get_object(pk, request.user)
        if calculation is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def put(self, request, pk):
        calculation = self.get_object(pk, request.user)
        if calculation is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            input1 = serializer.validated_data['input1']
            input2 = serializer.validated_data['input2']
            operator = serializer.validated_data['operator']

            try:
                if operator == '+':
                    result = input1 + input2
                elif operator == '-':
                    result = input1 - input2
                elif operator == '*':
                    result = input1 * input2
                elif operator == '/':
                    result = input1 / input2
                else:
                    return Response({'error': 'Invalid operator'}, status=status.HTTP_400_BAD_REQUEST)

                serializer.save(result=result)
                return Response(serializer.data)

            except ZeroDivisionError:
                return Response({'error': 'Division by zero'}, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UserProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            profile = request.user.profile
            serializer = UserProfileSerializer(profile)
            return Response(serializer.data)
        except UserProfile.DoesNotExist:
            UserProfile.objects.create(user=request.user)
            profile = request.user.profile
            serializer = UserProfileSerializer(profile)
            return Response(serializer.data)