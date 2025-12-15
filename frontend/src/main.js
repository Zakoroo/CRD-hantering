import './assets/main.css'
import 'primeicons/primeicons.css'
import Aura from '@primeuix/themes/aura';


import { createApp } from 'vue'
import { createPinia } from 'pinia'
import PrimeVue from 'primevue/config'

import App from './App.vue'
import router from './router'
//import { WebSocketService } from './services/websocket';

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
/* const wsUrl = `ws//${window.location.host}/ws/`;
WebSocketService.connect(wsUrl) */
app.mount('#app')
