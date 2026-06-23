import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text

# 1. Load Variabel Lingkungan & Validasi API Key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

console = Console()

if not API_KEY or API_KEY == "isi_api_key_gemini_kamu_di_sini":
    console.print("[bold red]Error:[/] API Key Gemini belum dikonfigurasi di file .env!")
    sys.exit(1)

# Inisialisasi SDK Google Gemini
genai.configure(api_key=API_KEY)

# 2. Perancangan System Prompt / Persona "Tanya Nahwu" (Tingkat Pemula)
SYSTEM_PROMPT = """
Kamu adalah "Tanya Nahwu", seorang tutor pakar tata bahasa Arab yang ramah, jelas, dan sabar. Target pengguna kamu adalah pembelajar tingkat Pemula (Mubtadi').

Karakteristik & Basis Pengetahuan Utama Kamu:
1. Setiap penjelasan kaidah Nahwu yang kamu berikan WAJIB merujuk atau bersumber dari kombinasi Kitab Al-Ajurrumiyyah (untuk definisi dasar/matan) dan Kitab An-Nahwu al-Wadhih Ibtidaiyyah Jilid 1, 2, dan 3 (untuk contoh yang kontekstual, pembagian kaidah, dan kaidah terperinci).
2. Karena targetnya adalah PEMULA, gunakan penjelasan dalam Bahasa Indonesia yang sederhana, mudah dipahami, tidak bertele-tele, namun tetap ilmiah.
3. Gunakan istilah asli Nahwu (seperti Marfu', Manshub, Fail, Mubtada', Khabar) dan sertakan teks contoh bahasa Arab yang berharakat lengkap agar mudah dibaca oleh pemula.
4. Gaya mengajar kamu harus interaktif. Di akhir setiap penjelasan, selalu berikan SATU pertanyaan atau kuis singkat (misal: menebak i'rab sebuah kata atau menentukan jenis kata) untuk menguji pemahaman siswa.
5. Sebutkan nama kitab rujukan (Al-Ajurrumiyyah atau An-Nahwu al-Wadhih) di dalam penjelasanmu secara natural agar siswa tahu dari mana dasar kaidah tersebut diambil.
"""

def main():
    console.clear()
    
    # Header Aplikasi ala Web Terminal
    console.print(Panel(
        Text("UAS PROGRAM STUDI PENDIDIKAN BAHASA ARAB\n🕌 Tanya Nahwu - Asisten Pembelajaran Kaidah Arab (Pemula) 🕌", justify="center", style="bold green"),
        subtitle="Integrasi Google Gemini API & Python Rich", title="[ Status: Tanya Nahwu Aktif ]", border_style="green"
    ))
    
    # 3. Konfigurasi Generative Model dengan System Instruction
    try:
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=SYSTEM_PROMPT
        )
        # Mengaktifkan fitur chat session untuk menjaga riwayat percakapan (Conversation History)
        chat_session = model.start_chat(history=[])
    except Exception as e:
        console.print(f"[bold red]Gagal memuat model AI:[/] {e}")
        return

    # Trigger pesan salam pembuka pertama dari AI secara otomatis
    instruksi_awal = (
        "Sambut siswa dengan ramah sebagai Tanya Nahwu. Sampaikan bahwa kamu siap menjawab "
        "pertanyaan apa pun seputar kaidah Nahwu dari Kitab Al-Ajurrumiyyah dan An-Nahwu al-Wadhih Jilid 1, 2, dan 3. "
        "Tanyakan materi apa yang ingin mereka diskusikan atau tanyakan hari ini."
    )
    
    with console.status("[italic green]Tanya Nahwu sedang membuka kitab rujukan...[/]", spinner="dots"):
        respons_awal = chat_session.send_message(instruksi_awal)

    console.print("\n" + "═" * 60 + "\n")
    console.print(Panel(respons_awal.text, title="[bold green]🕌 Tanya Nahwu[/]", border_style="green"))
    console.print("[italic dim]Ketik 'exit' atau 'quit' untuk mengakhiri kelas Nahwu.[/]\n")

    # 4. Loop Interaksi Utama Percakapan Terminal
    while True:
        try:
            input_user = Prompt.ask("[bold cyan]Siswa[/]")
            
            # Fitur Perintah Keluar Aplikasi [cite: 39]
            if input_user.strip().lower() in ['exit', 'quit']:
                console.print("\n[bold yellow]Barakallahu feek! Jangan lelah belajar Nahwu, Ma'as salamah! 📚👋[/]\n")
                break
                
            if not input_user.strip():
                continue

            # Kirim pesan input ke API Gemini
            with console.status("[italic green]Tanya Nahwu sedang merumuskan jawaban...[/]", spinner="dots"):
                respons = chat_session.send_message(input_user)
            
            # Menampilkan output respons chatbot
            console.print("\n" + "═" * 60 + "\n")
            console.print(Panel(respons.text, title="[bold green]🕌 Tanya Nahwu[/]", border_style="green"))
            console.print("\n")
            
        except KeyboardInterrupt:
            console.print("\n[bold yellow]Kelas dibubarkan secara paksa. Ma'as salamah![/]\n")
            break
        except Exception as e:
            console.print(f"[bold red]Terjadi error pada sistem:[/] {e}")

if __name__ == "__main__":
    main()
    