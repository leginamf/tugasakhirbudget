import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import plotly.graph_objects as go

# Konfigurasi halaman
st.set_page_config(page_title="BudgetKu Pro", layout="wide")

st.title("💰 BudgetKu Pro")
st.markdown("### Kelola Keuangan Pribadi dengan Mudah")

# Sidebar: Input data
st.sidebar.header("📊 Tambah Transaksi")
nama_transaksi = st.sidebar.text_input("Nama transaksi", "Beli kopi")
kategori = st.sidebar.selectbox("Kategori", ["Makanan", "Transport", "Belanja", "Hiburan", "Tabungan", "Lainnya"])
jumlah = st.sidebar.number_input("Jumlah (Rp)", min_value=0.0, value=25000.0, step=5000.0)
tanggal = st.sidebar.date_input("Tanggal", value=datetime.now())

if st.sidebar.button("➕ Tambah Transaksi", type="primary"):
    st.session_state.transaksi.append({
        'nama': nama_transaksi,
        'kategori': kategori,
        'jumlah': jumlah,
        'tanggal': tanggal
    })
    st.sidebar.success("Transaksi ditambahkan!")

# Inisialisasi session state
if 'transaksi' not in st.session_state:
    st.session_state.transaksi = []

# Tampilkan data
if st.session_state.transaksi:
    df = pd.DataFrame(st.session_state.transaksi)
    
    # Metrics utama
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        total_pengeluaran = df['jumlah'].sum()
        st.metric("💸 Total Pengeluaran", f"Rp {total_pengeluaran:,.0f}")
    with col2:
        rata_rata = df['jumlah'].mean()
        st.metric("📈 Rata-rata", f"Rp {rata_rata:,.0f}")
    with col3:
        hari_ini = df[df['tanggal']==datetime.now().date()]['jumlah'].sum()
        st.metric("📅 Hari Ini", f"Rp {hari_ini:,.0f}")
    with col4:
        tabungan = 0  # Bisa ditambah input gaji
        st.metric("🏦 Tabungan", f"Rp {tabungan:,.0f}")

    # Chart kategori
    st.subheader("📊 Pengeluaran per Kategori")
    fig_pie = px.pie(df, names='kategori', values='jumlah', hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)

    # Tabel transaksi
    st.subheader("📋 Riwayat Transaksi")
    st.dataframe(df.sort_values('tanggal', ascending=False), use_container_width=True)

    # Tips hemat
    pengeluaran_makan = df[df['kategori']=='Makanan']['jumlah'].sum()
    if pengeluaran_makan > total_pengeluaran * 0.3:
        st.warning("⚠️ Tips: Pengeluaran makanan > 30%! Coba bawa bekal.")
    
    st.success("✅ BudgetKu membantu kamu hemat hingga 20%!")
    
else:
    st.info("👆 Tambahkan transaksi pertama kamu di sidebar!")

# Footer
st.markdown("---")
st.markdown("*Aplikasi tugas oleh Legina - Universitas 2026*")