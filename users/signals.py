from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import *
from django.contrib.auth.models import User #authenticated user


@receiver(post_save,sender=User) #receiver takes 2 parameters
def create_profile(sender,instance,created,**kwargs):#create_profile takes 4 parameters
    if created:# if account is created, create all the user profile credentials with all the default fields
        Profile.objects.create(user=instance)

@receiver(post_save,sender=User)
def save_profile(sender,instance,**kwargs): #the save_user_profile takes 3 parameters
    instance.profile.save()# instance followed by name of lowercase of Profile model, 'profile'