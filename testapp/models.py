from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

class Calculation(models.Model):
    input1 = models.FloatField()
    input2 = models.FloatField()
    operator = models.CharField(max_length=1, choices=[('+', 'Addition'), ('-', 'Subtraction'), ('*', 'Multiplication'), ('/', 'Division')])
    result = models.FloatField(blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calculations')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.input1} {self.operator} {self.input2} = {self.result}'