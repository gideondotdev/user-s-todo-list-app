from celery import shared_task
from django.utils import timezone
from tasks.models import *
from twilio.rest import Client
from django.conf import settings
from django.contrib.auth.decorators import login_required

@login_required
@shared_task
def trigger_alarm(alarm_id):
    try:
        alarm = Task.objects.get(id=alarm_id)

        if alarm.is_sent:
            return "Already sent"

        print(f"⏰ ALARM: at {timezone.now()}")
        client = Client(settings.TWILIO_ACCOUNT_SID,
                        settings.TWILIO_AUTH_TOKEN )

        message = client.messages.create(
            body="Yap,thnx twilio!",
            from_=settings.TWILIO_PHONE_NUMBER,
            to=settings.MY_PHONE_NUMBER
        )

        print(message.body)

        alarm.is_sent = True
        alarm.save()

        return "Alarm triggered"

    except Task.DoesNotExist:
        return "Alarm not found"