from django.urls import path
from apps.main.views import *


app_name='main'
urlpatterns = [
    path('',media_admin),
]
