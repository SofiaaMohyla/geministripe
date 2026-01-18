from django.urls import path
from .views import *

app_name = "gemini_chat"

urlpatterns = [
    path("", ChatView.as_view(), name="chat"),
]
