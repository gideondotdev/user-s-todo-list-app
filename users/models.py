from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE) # A user can only have one profile
    real_name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='avatar',default='default.png')
    fair_procrastinator = models.BooleanField(default=False)
    medium_procrastinator = models.BooleanField(default=False)
    high_procrastinator = models.BooleanField(default=False)
    very_high_procrastinator = models.BooleanField(default=False)


    def __str__(self):
        return str(self.user.username)# When I click the Profile title in the Admin, I want identify all user's profiles by their names