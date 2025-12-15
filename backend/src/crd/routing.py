from django.urls import path
from modulars.realtime import ConsumerModular


websocket_urlpatterns = [
    # capture any channel that matches the regex pattern as model_name
    path(r'^ws/(?P<model_name>\w+)/$', ConsumerModular.as_asgi()),
]
