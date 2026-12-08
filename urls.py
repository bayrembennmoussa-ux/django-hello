import socket

from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse(f"<h1>Bonjour depuis Django !</h1><p>Servi par {socket.gethostname()}</p>")


urlpatterns = [path("", home)]
