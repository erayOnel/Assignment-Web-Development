# 1. Node.js imajını kullan
FROM node:22-alpine

# 2. Çalışma dizini
WORKDIR /app

# 3. Paket listesini kopyala ve yükle
COPY package*.json ./
RUN npm install

# 4. Tüm kodları kopyala
COPY . .

# 5. Uygulamayı başlat (host 0.0.0.0 dışarıdan erişim için şart)
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]