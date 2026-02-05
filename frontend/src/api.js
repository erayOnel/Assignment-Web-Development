import axios from 'axios';

// Backend'in temel adresi
const api = axios.create({
    baseURL: 'http://localhost:8000/v1', // v1 prefixini unutma!
});

export default api;