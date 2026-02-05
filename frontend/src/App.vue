<template>
  <div class="container">
    <nav>
      <h1>Kütüphane Yönetim Sistemi</h1>
    </nav>
    
    <div class="icerik">
      <router-view></router-view>
    </div>
  </div>
</template>

<style>
/* Genel Ayarlar */
.container { 
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
  max-width: 900px; 
  margin: 0 auto; 
  padding: 20px; 
}

/* Başlık Alanı */
nav { 
  text-align: center; /* Başlığı ortaladık */
  border-bottom: 2px solid #eee; 
  padding-bottom: 20px; 
  margin-bottom: 20px; 
}

h1 {
  color: #333;
  margin: 0;
  font-size: 2rem;
}
</style>