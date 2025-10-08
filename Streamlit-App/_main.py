import streamlit as st
import pandas as pd
from google import genai
import io
import PyPDF2

# PAGE CONFIG
st.set_page_config(
    page_title="Chat dengan Gemini",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Chat dengan Gemini")

# SIDEBAR
with st.sidebar:
    st.title("Tentang Aplikasi")
    st.write("""
    Aplikasi ini menggunakan model **Gemini** dari Google GenAI.
    Anda dapat memasukkan teks atau mengunggah file PDF untuk mendapatkan respon dari model.
    """)
    st.write("## ⚙️ Pengaturan")
    model = st.selectbox(
        "Pilih Model",
        ("gemini-2.5-flash-lite", "gemini-1.5-flash", "gemini-1.5-pro")
    )

    gemini_key = st.text_input(
        "Masukkan API Key Gemini Anda",
        type="password",
        value=""  # kosong, biar user isi sendiri
    )

    if st.button("🧹 Bersihkan Obrolan"):
        st.session_state["messages"] = []
        st.rerun()

# INIT CHAT STATE
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# SHOW CHAT HISTORY
for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# INPUT (TEXT / FILE)
uploaded_file = st.file_uploader("📄 Unggah file PDF (opsional)", type=["pdf"])

if prompt := st.chat_input("Ketikkan pertanyaan Anda..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        if not gemini_key:
            st.warning("⚠️ Masukkan API Key Gemini terlebih dahulu di sidebar.")
        else:
            # Inisialisasi klien Gemini
            client = genai.Client(api_key=gemini_key)

            # Jika user upload file PDF
            file_text = ""
            if uploaded_file is not None:
                pdf_reader = PyPDF2.PdfReader(uploaded_file)
                for page in pdf_reader.pages:
                    file_text += page.extract_text() or ""
                prompt = f"Teks dari file PDF:\n{file_text}\n\nPertanyaan pengguna: {prompt}"

            # Streaming respons dari Gemini
            response = client.models.generate_content_stream(
                model=model,
                contents=prompt
            )

            for chunk in response:
                if chunk.text:
                    full_response += chunk.text
                    message_placeholder.markdown(full_response + "▌")

            message_placeholder.markdown(full_response)
            st.session_state["messages"].append({"role": "assistant", "content": full_response})
