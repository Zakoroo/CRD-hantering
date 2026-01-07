import './assets/main.css'
import 'primeicons/primeicons.css'
import Aura from '@primeuix/themes/aura';


import { createApp } from 'vue'
import { createPinia } from 'pinia'
import PrimeVue from 'primevue/config'

import App from './App.vue'
import router from './router'
import { WebSocketService } from './services/websocket';
import axios from 'axios';

const server = window.location.hostname
const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(PrimeVue, {
    theme: {
        preset: Aura,
        options: {
            prefix: 'p',
            darkModeSelector: 'light',
            cssLayer: false
        }
    }
})
const wsUrl = `ws://${server}:8000/ws/gateway/`;
WebSocketService.connect(wsUrl)

if (import.meta.env.DEV){
    //Only for devMode
    // Clears database on launch. In order to seed - use button in navbar interface
    const api = axios.create({baseURL: `http://${server}:8000/api/clear`})
    await api.get();
}

app.mount('#app')
