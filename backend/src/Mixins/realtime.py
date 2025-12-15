import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.core.serializers.json import DjangoJSONEncoder


# --- THE SENDER ---
class RealtimeViewMixin:
    '''
    Inherit this in DRF ViewSets to auto-broadcast changes via Websockets.
    Payload format: {'model': 'product', 'action': 'create', 'data': {...}}
    '''

    def _get_ws_group_name(self):
        # Uses the model's standard plural name (e.g., 'products', 'tags')
        # Fallback to model_name + 's' if verbose name is missing
        meta = self.queryset.model._meta
        return (meta.verbose_name_plural or f'{meta.model_name}s').lower()

    def _broadcast(self, action, data):
        channel_layer = get_channel_layer()
        group_name = self._get_ws_group_name()
        model_name = self.queryset.model._meta.model_name

        async_to_sync(channel_layer.group_send)(
            group_name,
            {
                # Type must match the name in MainConsumer
                'type': 'group_broadcast',
                'message': {'model': model_name, 'action': action, 'data': data},
            },
        )

    # These methods automatically hook into Django REST Framework's logic
    def perform_create(self, serializer):
        instance = serializer.save()
        self._broadcast('create', serializer.data)
    
    def perform_update(self, serializer):
        instance = serializer.save()
        self._broadcast('update', serializer.data)

    def perform_destroy(self, instance):
        instance_id = instance.id
        instance.delete()
        self._broadcast('delete', {'id': instance_id})


# --- THE RECEIVER ---
class MainConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.subscribed_groups = set()
        await self.accept()

    async def disconnect(self, close_code):
        # Clean up all subscriptions on disconnect
        for group in self.subscribed_groups:
            await self.channel_layer.group_discard(group, self.channel_name)

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            command = data.get('command')
            group = data.get('group')

            if command == 'join' and group:
                await self.channel_layer.group_add(group, self.channel_name)
                self.subscribed_groups.add(group)

            elif command == 'leave' and group:
                await self.channel_layer.group_discard(group, self.channel_name)
                self.subscribed_groups.discard(group)
        except:
            print('Invalid data format!')

    async def group_broadcast(self, event):
        message = event['message']

        await self.send(
            text_data=json.dumps(
                {
                    'type': 'resource_event',
                    'data': message,
                },
                cls=DjangoJSONEncoder,
            )
        )
