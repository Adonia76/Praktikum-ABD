
# Streamlit Visualisasi Trashboom Smacly
# dibuat untuk tugas visualisasi data
# kelompok BUIH x SPI 🌊♻️

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Dashboard Sampah Trashboom BUIH x SPI")

st.write("""
Data ini diambil dari monitoring mingguan alat Trashboom yang dipasang di 
Pantai **Smacly**, hasil kolaborasi **Inovasi Sosial BUIH** dan **SPI**.

Tujuan visualisasi ini adalah untuk melihat perkembangan jumlah sampah laut 
yang berhasil ditangkap selama 10 minggu.
""")


# DATASET MANUAL (VERSI LAPANGAN SIMULASI)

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

st.subheader("Data Mentah")
st.dataframe(data)


# PILIHAN VISUALISASI DROPDOWN

st.subheader("Pilih Visualisasi")

pilihan = st.selectbox("Pilih tipe grafik:", ["Bar Chart", "Line Chart", "Area Chart", "Pie Chart", "Map"])

# tampilkan grafik sesuai pilihan user
if pilihan == "Bar Chart":
    st.bar_chart(data.set_index("Minggu")["Total_Sampah(kg)"])

elif pilihan == "Line Chart":
    st.line_chart(data.set_index("Minggu")["Total_Sampah(kg)"])

elif pilihan == "Area Chart":
    st.area_chart(data.set_index("Minggu")["Total_Sampah(kg)"])

elif pilihan == "Pie Chart":
    fig, ax = plt.subplots()
    ax.pie(data["Total_Sampah(kg)"], labels=data["Minggu"], autopct="%.1f%%")
    ax.set_title("Presentase Sampah Tertangkap per Minggu")
    st.pyplot(fig)

else:  # Map
    st.map(data[["lat","lon"]])


# SLIDER FILTER DATA

st.subheader("Filter Berdasarkan Jumlah Sampah")

batas = st.slider("Tampilkan hanya minggu dengan sampah ≥ (kg):", 0, 60, 30)
filtered = data[data["Total_Sampah(kg)"] >= batas]
st.dataframe(filtered)


# FOTO DOKUMENTASI

st.subheader("Dokumentasi Kegiatan Trashboom")

st.image("trashboom_spi.jpg", caption="Trashboom Smacly — BUIH x SPI", use_container_width=True)

st.markdown("""
Monitoring trashboom ini membantu mengetahui pola jumlah sampah laut, 
serta dapat dijadikan dasar untuk meningkatkan efektivitas alat dan 
pelibatan masyarakat sekitar.
""")
