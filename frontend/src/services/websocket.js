
import { useTagsStore } from '@/stores/tags';
import { useProductStore } from '@/stores/product'; 
import { useRequirementsStore } from '@/stores/requirements';


export const WebSocketService = {

    connect(url) {
        const ws = new WebSocket(url);
        
        ws.onopen = () => {
            console.log('WebSocket ansluten.');
        };

        this.ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            this.distributeMessage(data); // Skicka vidare
        };        
            
        this.ws.onclose = () => {
            console.log('WebSocket stängd.');
        };

        this.websocket.onerror = (error) => {
            console.error('WebSocket fel:', error);
        };
    },

    distributeMessage(data) {
        const productStore = useProductStore();
        const requirementsStore = useRequirementsStore();
        const tagsStore = useTagsStore();
        //Här ska stores för samtlig data finnas för att lätt kunna uppdatera alla delar av programmet.

        switch (data.type) {
            case 'REQUIREMENT':
                if (data.message.action == 'create')
                    requirementsStore.addRequirement(data.message.payload)
                else if (data.message.action == 'delete')
                    requirementsStore.removeRequirement(data.message.payload)
                else if (data.message.action == 'update')
                    requirementsStore.updateRequirement(data.message.payload.id, data.message.payload)
                break;
            
            case 'ARCHITECTURE':
                if(data.message.action == 'create')
                    requirementsStore.addArchitecture(data.message.payload)
                else if (data.message.action == 'delete')
                    requirementsStore.removeArchitecture(data.message.payload)
                else if (data.message.action == 'update')
                    requirementsStore.updateArchitecture(data.message.payload.id, data.message.payload)
                break; 
                //requirementstore behlver uppdateras med functioner för att skapa, ändra och ta bort arkitektur.

            case 'PRODUCT':
                if (data.message.action == 'create')
                    productStore.addProduct(data.message.payload)
                else if (data.message.action == 'delete')
                    productStore.removeProduct(data.message.payload)
                break;
            
            case 'TAG':
                if (data.message.action == 'create')
                    tagsStore.addTag(data.message.payload)
                else if (data.message.action == 'delete')
                    tagsStore.removeTag(data.message.payload)
                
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