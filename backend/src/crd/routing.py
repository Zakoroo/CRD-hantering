"""WebSocket URL routing for real-time features.

Defines URL patterns for Django Channels WebSocket connections,
enabling live updates and real-time collaboration features.
"""

from django.urls import path
from Mixins.realtime import MainConsumer


# WebSocket connection patterns for Channels ASGI
websocket_urlpatterns = [
    # Main WebSocket gateway for real-time requirement updates
    path(r'ws/gateway/', MainConsumer.as_asgi()),
]
