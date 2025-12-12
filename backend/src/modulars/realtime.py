import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.core.serializers.json import DjangoJSONEncoder

# --- THE SENDER ---
class ViewModular:
    """
    Inherit this in your Views to auto-broadcast changes.
    """
    def _get_ws_group_name(self):
        # Example: Document -> 'documents'
        return f"{self.queryset.model._meta.model_name}s"

    def _broadcast(self, action, data):
        channel_layer = get_channel_layer()
        group_name = self._get_ws_group_name()
        
        # POLISH: Get the singular model name (e.g., 'document')
        model_name = self.queryset.model._meta.model_name

        async_to_sync(channel_layer.group_send)(
            group_name,
            {
                "type": "global_broadcast", 
                "message": {
                    "action": action,
                    # Dynamic Key! If model is Document, key is 'document'.
                    model_name: data 
                }
            }
        )

    # These methods automatically hook into Django REST Framework's logic
    def perform_create(self, serializer):
        instance = serializer.save()
        self._broadcast("create", serializer.data)

    def perform_destroy(self, instance):
        doc_id = instance.id
        instance.delete()
        self._broadcast("delete", {"id": doc_id})

    def perform_update(self, serializer):
        instance = serializer.save()
        self._broadcast("update", serializer.data)


# --- THE RECEIVER ---
class ConsumerModular(AsyncWebsocketConsumer):
    async def connect(self):
        # Grabs 'document' from the URL
        self.model_name = self.scope['url_route']['kwargs']['model_name']
        
        # Since extracted from the URL it will already be plural
        self.group_name = self.model_name

        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def global_broadcast(self, event):
        message = event['message']
        
        # Send to Frontend using Django's smart JSON Encoder
        # This prevents crashes with UUIDs or Datetimes
        await self.send(text_data=json.dumps({
            'type': 'doc_update',
            'data': message
        }, cls=DjangoJSONEncoder))