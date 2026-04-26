from django import forms
from .models import *


class NotificationCheckForm(forms.ModelForm):
    
    class Meta:
        model = Notification
        fields = ['checked']