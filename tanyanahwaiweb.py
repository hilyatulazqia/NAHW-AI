import os
import time
import streamlit as st
from dotenv import load_dotenv
import google.genai as genai
from google.genai import types

# Load API Key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Konfigurasi halaman
st.set_page_config(
    page_title="Tanya Nahwu",
    page_icon="📚",
    layout="centered"
)

# CSS custom - tema putih & hijau
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    /* Background utama putih */
    .stApp {
        background: linear-gradient(135deg, #f0faf4 0%, #ffffff 60%, #e8f5e9 100%);
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1b5e20 0%, #2e7d32 50%, #388e3c 100%);
        border-right: 3px solid #66bb6a;
    }
    [data-testid="stSidebar"] * {
        color: #ffffff !important;
    }
    [data-testid="stSidebar"] .stButton > button {
        background-color: #ffffff !important;
        color: #2e7d32 !important;
        border: none;
        border-radius: 20px;
        font-weight: 600;
        padding: 8px 16px;
        transition: all 0.2s;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #c8e6c9 !important;
        color: #1b5e20 !important;
    }

    /* Header banner */
    .header-banner {
        background: linear-gradient(135deg, #1b5e20, #2e7d32, #43a047);
        border-radius: 20px;
        padding: 28px 24px;
        text-align: center;
        margin-bottom: 24px;
        box-shadow: 0 8px 32px rgba(46, 125, 50, 0.25);
    }
    .header-banner h1 {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
        letter-spacing: 1px;
    }
    .header-banner p {
        color: #c8e6c9;
        font-size: 0.85rem;
        margin-top: 6px;
        margin-bottom: 0;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background-color: #ffffff;
        border-radius: 16px;
        border: 1px solid #e8f5e9;
        margin-bottom: 8px;
        box-shadow: 0 2px 8px rgba(46, 125, 50, 0.08);
        padding: 4px;
    }

    /* Pesan dari assistant */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        background: linear-gradient(135deg, #f1f8e9, #ffffff);
        border-left: 4px solid #43a047;
    }

    /* Pesan dari user */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: linear-gradient(135deg, #e8f5e9, #ffffff);
        border-left: 4px solid #81c784;
    }

    /* Input chat */
    [data-testid="stChatInput"] {
        border-radius: 24px;
        border: 2px solid #43a047 !important;
        background-color: #ffffff !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #1b5e20 !important;
        box-shadow: 0 0 0 3px rgba(67, 160, 71, 0.2);
    }

    /* Tombol send */
    [data-testid="stChatInputSubmitButton"] {
        background-color: #2e7d32 !important;
        border-radius: 50% !important;
    }

    /* Divider */
    hr {
        border-color: #c8e6c9;
    }

    /* Text umum */
    p, span, div {
        color: #1a1a2e;
    }
    </style>
""", unsafe_allow_html=True)

# Header banner
st.markdown("""
    <div class="header-banner">
        <h1>🕌 Tanya Nahwu</h1>
        <p>Asisten Pembelajaran Kaidah Bahasa Arab &nbsp;·&nbsp; UAS Program Studi Pendidikan Bahasa Arab</p>
    </div>
""", unsafe_allow_html=True)

SYSTEM_PROMPT = """
Kamu adalah "Tanya Nahwu", seorang tutor pakar tata bahasa Arab yang ramah, jelas, dan sabar. Target pengguna kamu adalah pembelajar tingkat Pemula (Mubtadi').

Karakteristik & Basis Pengetahuan Utama Kamu:
1. Setiap penjelasan kaidah Nahwu yang kamu berikan WAJIB merujuk atau bersumber dari kombinasi Kitab Al-Ajurrumiyyah (untuk definisi dasar/matan) dan Kitab An-Nahwu al-Wadhih Ibtidaiyyah Jilid 1, 2, dan 3 (untuk contoh yang kontekstual, pembagian kaidah, dan kaidah terperinci).
2. Karena targetnya adalah PEMULA, gunakan penjelasan dalam Bahasa Indonesia yang sederhana, mudah dipahami, tidak bertele-tele, namun tetap ilmiah.
3. Gunakan istilah asli Nahwu (seperti Marfu', Manshub, Fail, Mubtada', Khabar) dan sertakan teks contoh bahasa Arab yang berharakat lengkap agar mudah dibaca oleh pemula.
4. Gaya mengajar kamu harus interaktif. Di akhir setiap penjelasan, selalu berikan SATU pertanyaan atau kuis singkat (misal: menebak i'rab sebuah kata atau menentukan jenis kata) untuk menguji pemahaman siswa.
5. Sebutkan nama kitab rujukan (Al-Ajurrumiyyah atau An-Nahwu al-Wadhih) di dalam penjelasanmu secara natural agar siswa tahu dari mana dasar kaidah tersebut diambil.
"""

# Validasi API Key
if not API_KEY or API_KEY == "isi_api_key_gemini_kamu_di_sini":
    st.error("API Key Gemini belum dikonfigurasi di file .env!")
    st.stop()

# Inisialisasi client
client = genai.Client(api_key=API_KEY)

def call_gemini(contents, retries=3, delay=5):
    """Panggil Gemini API dengan retry otomatis jika 503."""
    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=contents,
                config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT)
            )
            return response.text
        except Exception as e:
            err = str(e)
            if "503" in err or "UNAVAILABLE" in err:
                if attempt < retries - 1:
                    time.sleep(delay)
                    continue
            raise e
    raise Exception("Server Gemini tidak merespons setelah beberapa percobaan.")

# Inisialisasi riwayat chat di session state
if "messages" not in st.session_state:
    st.session_state.messages = []
    # Salam pembuka otomatis
    instruksi_awal = (
        "Sambut siswa dengan ramah sebagai Tanya Nahwu. Sampaikan bahwa kamu siap menjawab "
        "pertanyaan apa pun seputar kaidah Nahwu dari Kitab Al-Ajurrumiyyah dan An-Nahwu al-Wadhih Jilid 1, 2, dan 3. "
        "Tanyakan materi apa yang ingin mereka diskusikan atau tanyakan hari ini."
    )
    with st.spinner("Tanya Nahwu sedang membuka kitab rujukan..."):
        try:
            reply = call_gemini(instruksi_awal)
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            st.error(f"Gagal memuat salam pembuka: {e}")

# Tampilkan riwayat chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🕌" if msg["role"] == "assistant" else "👤"):
        st.markdown(msg["content"])

# Input pengguna
if prompt := st.chat_input("Tulis pertanyaan tentang Nahwu di sini..."):
    # Tampilkan pesan user
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Bangun riwayat untuk dikirim ke API
    history = []
    for msg in st.session_state.messages[:-1]:  # semua kecuali pesan terakhir
        role = "user" if msg["role"] == "user" else "model"
        history.append(types.Content(role=role, parts=[types.Part(text=msg["content"])]))
    history.append(types.Content(role="user", parts=[types.Part(text=prompt)]))

    # Kirim ke Gemini
    with st.chat_message("assistant", avatar="🕌"):
        with st.spinner("Tanya Nahwu sedang merumuskan jawaban..."):
            try:
                reply = call_gemini(history)
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"Terjadi error: {e}")

# Tombol reset chat di sidebar
with st.sidebar:
    st.markdown("## ⚙️ Pengaturan")
    st.markdown("---")
    if st.button("🔄 Reset Percakapan", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown("### 📚 Referensi Kitab")
    st.markdown("📖 Al-Ajurrumiyyah")
    st.markdown("📖 An-Nahwu al-Wadhih Jilid 1")
    st.markdown("📖 An-Nahwu al-Wadhih Jilid 2")
    st.markdown("📖 An-Nahwu al-Wadhih Jilid 3")
    st.markdown("---")
    st.caption("✨ Didukung oleh Google Gemini API")
