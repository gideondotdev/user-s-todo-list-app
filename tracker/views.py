from django.shortcuts import render, redirect
from django.utils import timezone
from datetime import datetime
from .models import *
from .tasks import trigger_alarm
from django.contrib.auth.decorators import login_required


@login_required
def reminder(request):
    if request.method == "POST":
        title = request.POST.get("title")
        run_at_raw = request.POST.get("run_at")

        # 🔥 STEP 1: validate input
        if not run_at_raw:
            return render(request, "create_alarm.html", {"error": "Missing datetime"})

        # 🔥 STEP 2: convert manually (more reliable than parse_datetime)
        run_at = datetime.fromisoformat(run_at_raw)

        # 🔥 STEP 3: make timezone-aware
        if run_at.tzinfo is None:
            run_at = timezone.make_aware(run_at)

        alarm = Alarm.objects.create(
            title=title,
            run_at=run_at
        )

        delay = (run_at - timezone.now()).total_seconds()
        if delay < 0:
            delay = 0

        trigger_alarm.apply_async((alarm.id,), countdown=delay)

        return redirect("/")

    return render(request, "tracker/reminder.html")



