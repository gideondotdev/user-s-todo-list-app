from django.db import models

# Create your models here.
from django.db import models

class Alarm(models.Model):
    title = models.CharField(max_length=200)
    run_at = models.DateTimeField()
    is_sent = models.BooleanField(default=False)

    def __str__(self):
        return self.title