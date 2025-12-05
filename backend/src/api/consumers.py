import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ProductConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Alla produkt-klienter går in i samma grupp
        self.group_name = "products"

        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    async def receive(self, text_data=None, bytes_data=None):
        """
        Om frontend vill skicka något till backend via WS (används bara för testning).
        Vi kan bara echoa eller ignorera.
        """
        if text_data is None:
            return

        print("WS RECEIVED IN BACKEND:", text_data)
        data = json.loads(text_data)

        # Exempel: skicka vidare till alla i gruppen
        await self.channel_layer.group_send(
            self.group_name,
            {
                "type": "products.message",
                "data": data,
            }
        )

    async def products_message(self, event):
        """
        Tar emot meddelanden från group_send och skickar till klienten.
        """
        await self.send(text_data=json.dumps(event["data"]))


class TagConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Alla tag-klienter går in i samma grupp
        self.group_name = "tags"

        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    async def receive(self, text_data=None, bytes_data=None):
        """
        Om frontend vill skicka något till backend via WS (används bara för testning).
        """
        if text_data is None:
            return

        data = json.loads(text_data)

        # Skicka vidare till alla i 'tags'-gruppen
        await self.channel_layer.group_send(
            self.group_name,
            {
                "type": "tags.message",
                "data": data,
            }
        )

    async def tags_message(self, event):
        """
        Tar emot meddelanden från group_send och skickar till klienten.
        """
        await self.send(text_data=json.dumps(event["data"]))