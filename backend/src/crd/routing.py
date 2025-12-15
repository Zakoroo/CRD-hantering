from django.urls import path
from Mixins.realtime import MainConsumer


websocket_urlpatterns = [
    # Entry point for establishing ws connections
    path(r'ws/gateway/', MainConsumer.as_asgi()),
]
