import socket

from django.http import HttpResponse
from django.urls import path


def index(request):
    return HttpResponse(
        "<h1>Bonjour depuis Django 🚀</h1>"
        f"<p>Application Django déployée automatiquement sur <b>{socket.gethostname()}</b>.</p>"
    )


urlpatterns = [path("", index)]
