from django.shortcuts import render
from tasks.models import *

#from twilio.rest import Client
#import twilio_keys





# Create your views here.

#sms notifier
#windows notifier
#email notifier
#may be whatsapp


def notification_option_view(request):

    print('hello world')
    return render(request,'notifications/notification_options.html')