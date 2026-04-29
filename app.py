import streamlit as st
from PyPDF2 import PdfReader
import zipfile
from io import BytesIO

st.title("📄 Konversi Banyak PDF ke TXT")

st.write("Upload beberapa file PDF, lalu sistem akan mengubahnya menjadi file TXT.")

uploaded_files = st.file_uploader(
    "Upload PDF",
    type="pdf",
    accept_multiple_files=True
)

if uploaded_files:
    st.success(f"{len(uploaded_files)} file berhasil diupload")

    zip_buffer = BytesIO()

    with zipfile.ZipFile(zip_buffer, "w") as zip_file:

        for file in uploaded_files:
            filename = file.name
            txt_filename = filename.replace(".pdf", ".txt")

            st.write(f"🔄 Memproses: {filename}")

            try:
                reader = PdfReader(file)
                text = ""

                for i, page in enumerate(reader.pages):
                    try:
                        text += page.extract_text() or ""
                    except Exception as e:
                        st.warning(f"Gagal halaman {i+1} di {filename}")

                zip_file.writestr(txt_filename, text)

                st.success(f"✅ Berhasil: {txt_filename}")

            except Exception as e:
                st.error(f"❌ Gagal: {filename}")

    st.download_button(
        label="📥 Download Semua Hasil (ZIP)",
        data=zip_buffer.getvalue(),
        file_name="hasil_konversi.zip",
        mime="application/zip"
    )
