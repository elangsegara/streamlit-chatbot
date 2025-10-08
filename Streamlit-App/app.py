import streamlit as st
from google import genai
import PyPDF2

def gemini_model(content: str, model: str, gemini_key):
    client = genai.Client(api_key=gemini_key)
    response = client.models.generate_content(
        model=model,
        contents=content,
    )
    st.write("### Gemini Response")
    st.write(response.text)

def main():
    st.title("Aplikasi dengan Google Gemini-Flash-Lite-Latest")
    st.write("Masukkan teks atau unggah file untuk mendapatkan respon dari model Gemini.")

    user_text = st.chat_input("Ketikkan pertanyaan Anda...")
    uploaded_file = st.file_uploader(
        "Atau unggah file (txt/pdf/csv/docx)", 
        type=["txt", "pdf", "csv", "docx"]
    )

    with st.sidebar:
        st.title("Tentang Aplikasi")
        st.write("""
        Aplikasi ini menggunakan model Gemini-Flash-Lite-Latest dari Google GenAI.
        Anda dapat memasukkan teks atau mengunggah file untuk mendapatkan respon dari model.
        """)
        st.write("## Pengaturan")
        model = st.selectbox(
            "Pilih Model",
            ("gemini-2.5-flash-lite", "gemini-1.5-flash", "gemini-1.5-pro")
        )
        gemini_key = st.text_input(
            "Masukkan API Key Gemini Anda",
            type="password",
            value=st.secrets["GEMINI_API_KEY"]
        )

    file_content = ""
    if uploaded_file is not None:
        if uploaded_file.type == "application/pdf":
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            for page in pdf_reader.pages:
                file_content += page.extract_text() + "\n"
        else:
            file_content = uploaded_file.getvalue().decode("utf-8", errors="ignore")

    # Only run Gemini if either text or file is provided
    if user_text or file_content:
        st.write(f"User: {user_text if user_text else '[No text input]'}")
        query = ""
        if file_content and user_text:
            query = f"""
            Berdasarkan teks berikut:
            {file_content}
            
            Jawab pertanyaan berikut dengan bahasa Indonesia:
            {user_text}
            """
        elif file_content:
            query = f"""
            Berikut adalah isi file yang diunggah:
            {file_content}
            
            Ringkas atau jelaskan isi file ini dengan bahasa Indonesia.
            """
        elif user_text:
            query = f"""
            Jawab pertanyaan berikut dengan bahasa Indonesia:
            {user_text}
            """
        gemini_model(query, model, gemini_key)

if __name__ == "__main__":
    main()
