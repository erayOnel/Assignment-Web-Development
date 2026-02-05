import { createApp } from 'vue'
import App from './App.vue'
import router from './router' // Router'ı dahil et
import './style.css'

const app = createApp(App)

app.use(router) // Router'ı kullan
app.mount('#app')