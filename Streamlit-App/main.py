import streamlit as st
import pandas as pd

st.title("Hello, Streamlit!")
st.header("Teks dan Konten Statis")
st.subheader("Subjudul")
st.text("Ini adalah teks biasa.")
st.subheader("Markdown")
st.markdown("Markdown adalah cara mudah untuk menampilkan teks dengan format tertentu.")
st.markdown("# Ini adalah Header H1 (Markdown)")
st.markdown("## Ini adalah Header H2 (Markdown)")
st.markdown("Ini adalah paragraf dengan **teks tebal** dan *teks miring*.")
st.markdown("- Poin daftar pertama\n- Poin daftar kedua\n- Poin daftar ketiga")
st.markdown("---")
st.markdown("> Ini adalah blok kutipan.")
st.markdown("Formula matematika(Latex)")
st.latex(r"c = \sqrt{a^2 + b^2}")
st.subheader("Kode")
kode = '''def hello_world():
    print("Hello, World!")'''
st.code(kode, language='python')

with st.expander("Input Pengguna"):
    st.subheader("Input pengguna")
    st.subheader("Tombol")
    if st.button("Klik Saya"):
        st.balloons()
    st.subheader("Input Teks")
    nama_pengguna = st.text_input("Masukkan nama Anda:")
    if nama_pengguna:
        st.write(f"Halo, {nama_pengguna}!")

komentar = st.text_area("Masukkan komentar Anda:")
if komentar:
    st.write("Komentar Anda:", komentar)
    st.write(komentar)

st.subheader("Input Angka")
angka = st.number_input("Masukkan angka:", min_value=0, max_value=100, value=50, step=1)
st.write("Angka yang Anda masukkan:", angka)

st.subheader("slider")
slider = st.slider("Pilih nilai:", min_value=0, max_value=100, value=25, step=1)
st.write("Nilai slider:", slider)
st.subheader("Pilih dari Daftar")
pilihan = st.selectbox("Pilih satu opsi:", ["Opsi 1", "Opsi 2", "Opsi 3"])
st.subheader("Pilihan tanggal")
tanggal = st.date_input("Pilih tanggal:", value=pd.to_datetime("2023-01-01"))
st.write(f"Tanggal yang Anda pilih: {tanggal}")
st.subheader("File Upload")
uploaded_file = st.file_uploader("Unggah file CSV:", type=["csv", "xlsx", "pdf"])
if uploaded_file is not None:
    if uploaded_file.type == "text/csv":
        df = pd.read_csv(uploaded_file)
        
    else:
        df = pd.read_excel(uploaded_file)
    st.write("Data dari file yang diunggah:")
    st.dataframe(df)

with st.expander("Data Terstruktur dan Media"):
    data = {
        "Nama": ["Alice", "Bob", "Charlie"],
        "Umur": [25, 30, 35],
        "Kota": ["New York", "Los Angeles", "Chicago"]
    }
    
    df = pd.DataFrame(data)

    st.table(df)
    st.markdown("---")
    st.dataframe(df)

    st.subheader("Gambar")
    alamat_gambar = "https://cdn.download.ams.birds.cornell.edu/api/v1/asset/97324181/320"
    st.image(alamat_gambar, caption="Contoh Gambar")

    with st.expander("Visualisasi Data"):
        import numpy as np
        import matplotlib.pyplot as plt

        x = np.linspace(0, 10, 100)
        y = np.sin(x)

        st.subheader("Grafik Sine Wave")
        fig, ax = plt.subplots()
        ax.plot(x, y)
        ax.set_title("Grafik Sine Wave")
        ax.set_xlabel("X")
        ax.set_ylabel("sin(X)")
        ax.legend()
        st.pyplot(fig)

        st.subheader("Histogram")
        data = np.random.randn(1000)
        fig, ax = plt.subplots()
        ax.hist(data, bins=30, alpha=0.7, color='blue')
        ax.set_title("Histogram")
        ax.set_xlabel("Nilai")
        ax.set_ylabel("Frekuensi")
        ax.legend()
        st.pyplot(fig)

        st.subheader("Plot bawaan streamlit")
        x_scatter = np.random.rand(100)
        y_scatter = np.random.rand(100)
        st.scatter_chart(pd.DataFrame({'x': x_scatter, 'y': y_scatter}))
        st.line_chart(pd.DataFrame({'data': np.random.randn(50).cumsum()}))
