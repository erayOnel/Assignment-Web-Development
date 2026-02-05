import { createRouter, createWebHistory } from 'vue-router';
// 1. Yeni sayfayı import et
import Kitaplar from './views/Kitaplar.vue';

const AnaSayfa = { template: '<h2>👋 Kütüphane Yönetim Paneline Hoş Geldiniz</h2>' }

const routes = [
    { path: '/', component: Kitaplar },

    { path: '/kitaplar', component: Kitaplar }
];

const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;