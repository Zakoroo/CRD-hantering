from django.urls import path

from .consumers import ProductConsumer, TagConsumer

websocket_urlpatterns = [
    path("ws/products/", ProductConsumer.as_asgi()),
    path("ws/tags/", TagConsumer.as_asgi())
]
