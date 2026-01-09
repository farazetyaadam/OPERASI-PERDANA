import os
import requests

def send_telegram_report(message):
    token = os.getenv('TELEGRAM_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    if not token or not chat_id:
        print("Error: Secrets Telegram belum lengkap!")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id, 
        "text": message, 
        "parse_mode": "HTML"
    }
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("Laporan terkirim!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Mengambil nama bot dan nama repo dari environment GitHub
    full_repo = os.getenv('GITHUB_REPOSITORY', 'Unknown/Unknown')
    bot_name = full_repo.split('/')[0]  # Mengambil 'bot1', 'bot2', dst
    repo_name = full_repo.split('/')[1] # Mengambil nama repo yang baru dibuat
    
    status_msg = (
        f"🎊 <b>UNIT BOT BERHASIL DIAKTIFKAN!</b>\n"
        f"--------------------------------\n"
        f"🤖 <b>Identitas:</b> {bot_name}\n"
        f"📁 <b>Repo Baru:</b> {repo_name}\n"
        f"📡 <b>Status:</b> Sinkronisasi Berhasil\n"
        f"--------------------------------\n"
        f"<i>Menunggu perintah selanjutnya dari TEMBUSLANGIT...</i>"
    )
    
    send_telegram_report(status_msg)
