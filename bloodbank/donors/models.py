from django.db import models
from django.contrib.auth.models import User

class Donor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    blood_group = models.CharField(max_length=5)
    age = models.IntegerField()
    phone = models.CharField(max_length=15)
    city = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='donors/', default='default.png')
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username
