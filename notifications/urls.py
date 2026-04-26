from django.urls import path
from . import views


urlpatterns = [
    path('',views.notification_option_view,name='notification-option')
]