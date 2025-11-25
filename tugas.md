### 1. Import Library

```python
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
```

Bagian ini memanggil library yang dibutuhkan:

| Library      | Fungsi                              |
| ------------ | ----------------------------------- |
| `streamlit`  | membuat aplikasi web interaktif     |
| `pandas`     | mengolah dan menampilkan data tabel |
| `matplotlib` | membuat grafik (pie chart)          |

---

### 2. Judul dan Penjelasan Aplikasi

```python
st.title("Dashboard Sampah Trashboom BUIH x SPI")

st.write("""
Data ini diambil dari monitoring mingguan alat Trashboom...
""")
```

Ini digunakan untuk menampilkan judul dan paragraf deskripsi tentang konteks data (Trashboom Smacly).

---

### 3. Membuat Dataset Manual (10 minggu monitoring)

```python
data = pd.DataFrame({
    "Minggu": [f"Minggu {i}" for i in range(1,11)],
    "Total_Sampah(kg)": [12,18,25,40,32,27,35,50,42,55],
    "lat": [-1.1843] * 10,
    "lon": [116.8520] * 10,
    "Jenis_Dominan": [
        "Plastik", "Styrofoam", "Botol Plastik", "Campuran", "Tali Kapal",
        "Plastik", "Jaring Ikan", "Plastik Keras", "Styrofoam", "Botol Plastik"
    ]
})
```

Bagian ini membuat DataFrame berisi:

* minggu 1–10
* jumlah sampah (kg)
* koordinat lokasi (untuk peta)
* jenis sampah dominan tiap minggu

---

### 4. Menampilkan Data Mentah di Layar

```python
st.subheader("Data Mentah")
st.dataframe(data)
```

Fungsinya untuk menampilkan tabel data agar pengguna bisa melihat data asli sebelum divisualisasikan.
![](Data_Mentah.png)

---

### 5. Dropdown untuk Memilih Jenis Visualisasi

```python
pilihan = st.selectbox("Pilih tipe grafik:", ["Bar Chart", "Line Chart", "Area Chart", "Pie Chart", "Map"])
```

Pada bagian ini, pengguna diberikan pilihan bentuk grafik.

---

### 6. Menampilkan Grafik Berdasarkan Pilihan Pengguna

Program menggunakan kondisi `if`:

| Pilihan    | Grafik yang ditampilkan          |
| ---------- | -------------------------------- |
| Bar Chart  | grafik batang                    |
| Line Chart | grafik garis                     |
| Area Chart | grafik area                      |
| Pie Chart  | diagram lingkaran                |
| Map        | menampilkan titik lokasi di peta |

Contoh bagian pie chart:

```python
elif pilihan == "Pie Chart":
    fig, ax = plt.subplots()
    ax.pie(data["Total_Sampah(kg)"], labels=data["Minggu"], autopct="%.1f%%")
    st.pyplot(fig)

```
![](pie.png)
![](Bar.png)
![](Line.png) 
![](Area.png) 
![](Map.png)  

---

### 7. Slider untuk Filter Data

```python
batas = st.slider("Tampilkan hanya minggu dengan sampah ≥ (kg):", 0, 60, 30)
filtered = data[data["Total_Sampah(kg)"] >= batas]
st.dataframe(filtered)
```

Bagian ini membuat fitur interaktif untuk menyaring data berdasarkan nilai minimal sampah.
![](Filter.png) 
---

### 8. Menampilkan Foto Dokumentasi

```python
st.image("trashboom_spi.jpg", caption="Trashboom Smacly — BUIH x SPI")
```

Ini menampilkan foto sebagai bukti kegiatan.
![](Dokumentasi.png) 
---

### 9. Penutup Berupa Narasi

```python
st.markdown("""
Monitoring trashboom ini membantu mengetahui pola jumlah sampah laut...
""")
```

Bagian ini memberikan penjelasan akhir tentang manfaat visualisasi data.

---