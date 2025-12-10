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

    async def product_event(self, event):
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

    async def tag_event(self, event):
        await self.send(text_data=json.dumps(event["data"]))


class ProductTagConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Alla tag-klienter går in i samma grupp
        self.group_name = "producttags"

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

    async def producttag_event(self, event):
        await self.send(text_data=json.dumps(event["data"]))


class ArchitectureConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Alla tag-klienter går in i samma grupp
        self.group_name = "architectures"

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

    async def architecture_event(self, event):
        await self.send(text_data=json.dumps(event["data"]))


class DocumentConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Alla tag-klienter går in i samma grupp
        self.group_name = "documents"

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

    async def document_event(self, event):
        await self.send(text_data=json.dumps(event["data"]))