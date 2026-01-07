
import { useTagsStore } from '@/stores/tags';
import { useProductStore } from '@/stores/product'; 
import { useRequirementsStore } from '@/stores/requirements';


export const WebSocketService = {

    connect(url) {
        const ws = new WebSocket(url);
        
        ws.onopen = () => {
            const groups = ['products', 'tags', 'requirements']
            groups.forEach(group => {
                ws.send(JSON.stringify({ command: 'join', group: group }))
            });
            console.log('WebSocket ansluten.');
        };

        ws.onmessage = (event) => {
            const message = JSON.parse(event.data);
            console.log("Mottagen WebSocket-meddelande:", message);
            this.distributeMessage(message.data); // Skicka vidare
        };        
            
        ws.onclose = () => {
            console.log('WebSocket stängd.');
        };

        ws.onerror = (error) => {
            console.error('WebSocket fel:', error);
        };
    },

    distributeMessage(payload) {
        const productStore = useProductStore();
        const requirementsStore = useRequirementsStore();
        const tagsStore = useTagsStore();
        
        switch (payload.model) {
            case 'requirement':
                if (payload.action == 'create')
                    console.log(payload.data),
                    requirementsStore.addRequirement(payload.data)
                else if (payload.action == 'delete')
                    requirementsStore.removeRequirement(payload.data.id)
                else if (payload.action == 'update')
                    requirementsStore.updateRequirement(payload.data.id, payload.data)
                break;
            case 'product':
                if (payload.action == 'create')
                    productStore.addProduct(payload.data)
                else if (payload.action == 'delete')
                    productStore.removeProduct(payload.data.id)
                else if (payload.action == 'update')
                    productStore.updateProduct(payload.data.id, payload.data)
                break;
            
            case 'tag':
                if (payload.action == 'create')
                    tagsStore.addTag(payload.data)
                else if (payload.action == 'delete')
                    tagsStore.removeTag(payload.data)
                else if (payload.action == 'update')
                    tagsStore.updateTag(payload.data.id, payload.data)
                
                break;
            
        }
    },

    sendMessage(message) {
        //Om vi använder oss av http api för att skicka saker till backend kommer denna inte behöva användas
        if (this.ws && this.isConnected) {
            this.ws.send(JSON.stringify(message));
        }
    }
}