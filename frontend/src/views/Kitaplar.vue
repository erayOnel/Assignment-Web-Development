<template>
  <div class="sayfa-kapsayici">
    
    <div class="baslik-alani">
      <h2>Kitap Listesi</h2>
      <div class="ust-butonlar">
        <button @click="modals.uye = true" class="btn-mini">👥 Üye Ekle</button>
        <button @click="modals.yazar = true" class="btn-mini">👤 Yazar Ekle</button>
        <button @click="modals.yayinevi = true" class="btn-mini">🏢 Yayınevi Ekle</button>
        <button @click="modals.kategori = true" class="btn-mini">📁 Kategori Ekle</button>
        <button @click="modals.kitap = true" class="btn-ekle">+ Yeni Kitap Ekle</button>
      </div>
    </div>

    <div v-if="yukleniyor" class="bilgi-mesaji">Veriler yükleniyor...</div>
    <div v-else-if="hata" class="hata">{{ hata }}</div>

    <table v-else>
      <thead>
        <tr>
          <th>Kitap Adı</th>
          <th>Yazar & Biyografi</th>
          <th>Yayınevi & Web</th>
          <th>Kategori</th>
          <th>Durum</th>
          <th style="width: 250px;">İşlemler</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="kitap in kitaplar" :key="kitap.id">
          <td><strong>{{ kitap.ad }}</strong></td>

          <td>
            <div v-if="kitap.yazar">
              <div>{{ kitap.yazar.ad }} {{ kitap.yazar.soyad }}</div>
              <div v-if="kitap.yazar.biyografi" style="font-size: 12px; color: #666; max-width: 200px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">
                {{ kitap.yazar.biyografi }}
              </div>
            </div>
            <span v-else>-</span>
          </td>

          <td>
            <div v-if="kitap.yayinevi">
              <div>{{ kitap.yayinevi.ad }}</div>
              <a v-if="kitap.yayinevi.web_sitesi"
                 :href="kitap.yayinevi.web_sitesi.startsWith('http') ? kitap.yayinevi.web_sitesi : 'http://' + kitap.yayinevi.web_sitesi"
                 target="_blank"
                 style="font-size: 12px; color: #007bff; text-decoration: none;">
                {{ kitap.yayinevi.web_sitesi }}
              </a>
            </div>
            <span v-else>-</span>
          </td>

          <td>{{ kitap.kategori ? kitap.kategori.ad : '-' }}</td>

          <td>
            <span :class="kitap.musait_mi ? 'etiket-yesil' : 'etiket-kirmizi'">
              {{ kitap.musait_mi ? 'Müsait' : 'Ödünçte' }}
            </span>
          </td>

          <td class="islemler">
            <button v-if="kitap.musait_mi" @click="oduncModalAc(kitap)" class="btn-odunc">📖 Ödünç Ver</button>
            <button v-else @click="iadeAl(kitap.id)" class="btn-iade">İade Al</button>
            <button @click="kitapSil(kitap.id)" class="btn-sil">Sil</button>
          </td>
        </tr>
      </tbody>
    </table>

    <div v-if="modals.kitap" class="modal-arkaplan">
      <div class="modal-kutu">
        <h3>Yeni Kitap Ekle</h3>
        <form @submit.prevent="kitapKaydet">
          <label>Kitap Adı:</label>
          <input v-model="formKitap.ad" required />

          <label>Sayfa Sayısı:</label>
          <input v-model="formKitap.sayfa_sayisi" type="number" required />

          <label>Yazar Seç:</label>
          <select v-model="formKitap.yazar_id" required>
            <option disabled value="">Lütfen seçiniz</option>
            <option v-for="yazar in listeler.yazarlar" :key="yazar.id" :value="yazar.id">
              {{ yazar.ad }} {{ yazar.soyad }}
            </option>
          </select>

          <label>Yayınevi Seç:</label>
          <select v-model="formKitap.yayinevi_id" required>
            <option disabled value="">Lütfen seçiniz</option>
            <option v-for="yayin in listeler.yayinevleri" :key="yayin.id" :value="yayin.id">
              {{ yayin.ad }}
            </option>
          </select>

          <label>Kategori Seç:</label>
          <select v-model="formKitap.kategori_id" required>
            <option disabled value="">Lütfen seçiniz</option>
            <option v-for="kat in listeler.kategoriler" :key="kat.id" :value="kat.id">
              {{ kat.ad }}
            </option>
          </select>

          <div class="modal-butonlar">
            <button type="submit" class="btn-kaydet">Kaydet</button>
            <button type="button" @click="modals.kitap = false" class="btn-iptal">Kapat</button>
          </div>
        </form>
      </div>
    </div>

    <div v-if="modals.yazar" class="modal-arkaplan">
      <div class="modal-kutu">
        <h3>Yeni Yazar Ekle</h3>
        <form @submit.prevent="yazarKaydet">
          <label>Ad:</label>
          <input v-model="formYazar.ad" required />
          <label>Soyad:</label>
          <input v-model="formYazar.soyad" required />
          <label>Biyografi:</label>
          <input v-model="formYazar.biyografi" />
          <div class="modal-butonlar">
            <button type="submit" class="btn-kaydet">Kaydet</button>
            <button type="button" @click="modals.yazar = false" class="btn-iptal">Kapat</button>
          </div>
        </form>
      </div>
    </div>

    <div v-if="modals.yayinevi" class="modal-arkaplan">
      <div class="modal-kutu">
        <h3>Yeni Yayınevi Ekle</h3>
        <form @submit.prevent="yayineviKaydet">
          <label>Yayınevi Adı:</label>
          <input v-model="formYayinevi.ad" required />
          <label>Web Sitesi:</label>
          <input v-model="formYayinevi.web_sitesi" />
          <div class="modal-butonlar">
            <button type="submit" class="btn-kaydet">Kaydet</button>
            <button type="button" @click="modals.yayinevi = false" class="btn-iptal">Kapat</button>
          </div>
        </form>
      </div>
    </div>

    <div v-if="modals.kategori" class="modal-arkaplan">
      <div class="modal-kutu">
        <h3>Yeni Kategori Ekle</h3>
        <form @submit.prevent="kategoriKaydet">
          <label>Kategori Adı:</label>
          <input v-model="formKategori.ad" required />
          <label>Açıklama:</label>
          <input v-model="formKategori.aciklama" />
          <div class="modal-butonlar">
            <button type="submit" class="btn-kaydet">Kaydet</button>
            <button type="button" @click="modals.kategori = false" class="btn-iptal">Kapat</button>
          </div>
        </form>
      </div>
    </div>

    <div v-if="modals.uye" class="modal-arkaplan">
      <div class="modal-kutu">
        <h3>Yeni Üye Kaydı</h3>
        <form @submit.prevent="uyeKaydet">
          <label>Üye Adı:</label>
          <input v-model="formUye.ad" required />
          <label>Üye Soyadı:</label>
          <input v-model="formUye.soyad" required />
          <div class="modal-butonlar">
            <button type="submit" class="btn-kaydet">Kaydet</button>
            <button type="button" @click="modals.uye = false" class="btn-iptal">Kapat</button>
          </div>
        </form>
      </div>
    </div>

    <div v-if="modals.odunc" class="modal-arkaplan">
      <div class="modal-kutu">
        <h3>📖 Kitap Ödünç Ver</h3>
        <p><strong>Kitap:</strong> {{ secilenKitap?.ad }}</p>

        <label>Üye Seçin:</label>
        <select v-model="formOdunc.uye_id" required>
            <option disabled value="">Lütfen üye seçiniz</option>
            <option v-for="uye in listeler.uyeler" :key="uye.id" :value="uye.id">
              {{ uye.ad }} {{ uye.soyad }}
            </option>
        </select>

        <div class="modal-butonlar">
          <button @click="oduncVer" class="btn-kaydet">Onayla</button>
          <button @click="modals.odunc = false" class="btn-iptal">İptal</button>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue';
import api from '../api';

const kitaplar = ref([]);
const yukleniyor = ref(true);
const hata = ref(null);
const secilenKitap = ref(null);

// Modal Görünürlük Kontrolü
const modals = reactive({
  kitap: false,
  yazar: false,
  yayinevi: false,
  kategori: false,
  uye: false,
  odunc: false
});

// Dropdown Listeleri
const listeler = reactive({
  yazarlar: [],
  yayinevleri: [],
  kategoriler: [],
  uyeler: []
});

// Form Verileri
const formKitap = reactive({ ad: '', sayfa_sayisi: '', yazar_id: '', yayinevi_id: '', kategori_id: '' });
const formYazar = reactive({ ad: '', soyad: '', biyografi: '' });
const formYayinevi = reactive({ ad: '', web_sitesi: '' });
const formKategori = reactive({ ad: '', aciklama: '' });
const formUye = reactive({ ad: '', soyad: '' });
const formOdunc = reactive({ uye_id: '' });

// --- 1. VERİLERİ ÇEKME ---
const verileriYukle = async () => {
  try {
    yukleniyor.value = true;
    const [kitapRes, yazarRes, yayineviRes, kategoriRes, uyeRes] = await Promise.all([
      api.get('/kitap/'),
      api.get('/yazar/'),
      api.get('/yayinevi/'),
      api.get('/kategori/'),
      api.get('/uye/')
    ]);

    kitaplar.value = kitapRes.data;
    listeler.yazarlar = yazarRes.data;
    listeler.yayinevleri = yayineviRes.data;
    listeler.kategoriler = kategoriRes.data;
    listeler.uyeler = uyeRes.data;
    hata.value = null;

  } catch (err) {
    hata.value = "Veri hatası: " + (err.message || "Sunucuya ulaşılamadı");
    console.error(err);
  } finally {
    yukleniyor.value = false;
  }
};

// --- EKLEME İŞLEMLERİ ---

const kitapKaydet = async () => {
  try {
    const veri = { ...formKitap, sayfa_sayisi: parseInt(formKitap.sayfa_sayisi) };
    await api.post('/kitap/', veri);
    alert("Kitap başarıyla eklendi!");
    modals.kitap = false;
    formKitap.ad = ''; formKitap.sayfa_sayisi = ''; formKitap.yazar_id = '';
    verileriYukle();
  } catch (err) { alert("Hata: " + (err.response?.data?.detail || err.message)); }
};

const yazarKaydet = async () => {
  try {
    await api.post('/yazar/', formYazar);
    alert("Yazar eklendi!");
    modals.yazar = false;
    formYazar.ad = ''; formYazar.soyad = ''; formYazar.biyografi = '';
    verileriYukle();
  } catch (err) { alert("Hata: " + (err.response?.data?.detail || err.message)); }
};

const yayineviKaydet = async () => {
  try {
    await api.post('/yayinevi/', formYayinevi);
    alert("Yayınevi eklendi!");
    modals.yayinevi = false;
    formYayinevi.ad = ''; formYayinevi.web_sitesi = '';
    verileriYukle();
  } catch (err) { alert("Hata: " + (err.response?.data?.detail || err.message)); }
};

const kategoriKaydet = async () => {
  try {
    await api.post('/kategori/', formKategori);
    alert("Kategori eklendi!");
    modals.kategori = false;
    formKategori.ad = ''; formKategori.aciklama = '';
    verileriYukle();
  } catch (err) { alert("Hata: " + (err.response?.data?.detail || err.message)); }
};

const uyeKaydet = async () => {
  try {
    await api.post('/uye/', formUye);
    alert("Üye başarıyla oluşturuldu!");
    modals.uye = false;
    formUye.ad = ''; formUye.soyad = '';
    verileriYukle();
  } catch (err) { alert("Hata: " + (err.response?.data?.detail || err.message)); }
};

// --- DİĞER İŞLEMLER ---

const kitapSil = async (id) => {
  if (!confirm("Bu kitabı silmek istediğinize emin misiniz?")) return;
  try {
    await api.delete(`/kitap/${id}`);
    kitaplar.value = kitaplar.value.filter(k => k.id !== id);
  } catch (err) { alert("Silinemedi: " + err.message); }
};

const oduncModalAc = (kitap) => {
  secilenKitap.value = kitap;
  formOdunc.uye_id = "";
  modals.odunc = true;
};

const oduncVer = async () => {
  if (!formOdunc.uye_id) return alert("Lütfen listeden bir üye seçiniz!");
  try {
    await api.post('/odunc/ver', {
      kitap_id: secilenKitap.value.id,
      uye_id: formOdunc.uye_id
    });
    alert("Kitap ödünç verildi.");
    modals.odunc = false;
    verileriYukle();
  } catch (err) { alert("Hata: " + (err.response?.data?.detail || err.message)); }
};

const iadeAl = async (kitapId) => {
  if (!confirm("Kitabı iade almak istiyor musunuz?")) return;
  try {
    await api.post(`/odunc/iade/${kitapId}`);
    alert("İade işlemi başarılı.");
    verileriYukle();
  } catch (err) { alert("Hata: " + (err.response?.data?.detail || err.message)); }
};

onMounted(() => {
  verileriYukle();
});
</script>

<style scoped>
/* Genel Düzen */
.sayfa-kapsayici { padding: 20px; font-family: 'Segoe UI', sans-serif; }
.baslik-alani {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  flex-wrap: wrap;
  gap: 15px;
}

/* Buton Grubu */
.ust-butonlar { display: flex; gap: 10px; flex-wrap: wrap;}

/* Buton Stilleri */
.btn-mini {
  background-color: white;
  color: #28a745;
  border: 1px solid #28a745;
  padding: 8px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 13px;
  font-weight: 600;
  transition: all 0.2s ease-in-out;
}
.btn-mini:hover {
  background-color: #28a745;
  color: white;
}

.btn-ekle {
  background-color: #28a745;
  color: white;
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
  font-weight: bold;
  transition: background-color 0.2s;
}
.btn-ekle:hover { background-color: #218838; }

/* Tablo Tasarımı */
table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 10px;
  background-color: white;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  border-radius: 8px;
  overflow: hidden;
}
th, td { border-bottom: 1px solid #eee; padding: 12px 15px; text-align: left; }
th { background-color: #f8f9fa; font-weight: 600; color: #333; }
tr:hover { background-color: #f1f1f1; }

/* İşlem Butonları */
.islemler { display: flex; gap: 8px; }
.btn-sil { background-color: #dc3545; color: white; border: none; padding: 6px 12px; cursor: pointer; border-radius: 4px; transition: 0.2s;}
.btn-sil:hover { background-color: #c82333; }
.btn-odunc { background-color: #007bff; color: white; border: none; padding: 6px 12px; cursor: pointer; border-radius: 4px; transition: 0.2s;}
.btn-odunc:hover { background-color: #0056b3; }
.btn-iade { background-color: #ffc107; color: #333; border: none; padding: 6px 12px; cursor: pointer; border-radius: 4px; transition: 0.2s;}
.btn-iade:hover { background-color: #e0a800; }

/* Modal Stilleri */
.modal-arkaplan {
  position: fixed; top: 0; left: 0;
  width: 100%; height: 100%;
  background: rgba(0,0,0,0.5);
  display: flex; justify-content: center; align-items: center;
  z-index: 1000;
}
.modal-kutu {
  background: white;
  padding: 25px;
  border-radius: 10px;
  width: 350px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.3);
}
.modal-kutu h3 { margin-top: 0; margin-bottom: 20px; color: #333; }
.modal-kutu label { display: block; margin-bottom: 5px; font-weight: 500; font-size: 13px; color: #666; }
.modal-kutu input, .modal-kutu select {
  width: 100%;
  padding: 10px;
  margin-bottom: 15px;
  border: 1px solid #ddd;
  border-radius: 5px;
  box-sizing: border-box;
  background: #fff;
}

.modal-butonlar { display: flex; justify-content: flex-end; margin-top: 10px; }
.btn-kaydet { background-color: #007bff; color: white; border: none; padding: 10px 20px; border-radius: 4px; cursor: pointer; transition: 0.2s;}
.btn-kaydet:hover { background-color: #0056b3; }
.btn-iptal { background-color: #6c757d; color: white; border: none; padding: 10px 20px; border-radius: 4px; cursor: pointer; margin-left: 10px; transition: 0.2s;}
.btn-iptal:hover { background-color: #5a6268; }

/* Etiketler */
.etiket-yesil { background-color: #d4edda; color: #155724; padding: 5px 12px; border-radius: 20px; font-weight: bold; font-size: 12px; }
.etiket-kirmizi { background-color: #f8d7da; color: #721c24; padding: 5px 12px; border-radius: 20px; font-weight: bold; font-size: 12px; }
.hata { color: red; background: #ffeaea; padding: 10px; border-radius: 5px; margin-bottom: 20px; }
.bilgi-mesaji { color: #666; font-style: italic; }
</style>