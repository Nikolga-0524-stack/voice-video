import requests
from dotenv import load_dotenv
import os
import subprocess
import sys

# === ЗАГРУЗКА СЕКРЕТОВ ИЗ .env ===
load_dotenv()
FOLDER_ID = os.getenv("FOLDER_ID")
IAM_TOKEN = os.getenv("IAM_TOKEN")

if not FOLDER_ID or not IAM_TOKEN:
    print("❌ Ошибка: FOLDER_ID или IAM_TOKEN не заданы в файле .env")
    print("Создайте файл .env в корне проекта со строками:")
    print("FOLDER_ID=ваш-folder-id")
    print("IAM_TOKEN=ваш-iam-token")
    sys.exit(1)

# === ЧТЕНИЕ ТЕКСТА ===
try:
    with open("text.txt", "r", encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        print("❌ Файл text.txt пустой!")
        sys.exit(1)
except FileNotFoundError:
    print("❌ Файл text.txt не найден!")
    sys.exit(1)

print(f"🎙️  Озвучиваю текст ({len(text)} символов):\n'{text[:60]}{'...' if len(text) > 60 else ''}'\n")

# === ЗАПРОС К SPEECHKIT ===
url = "https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize"
headers = {
    "Authorization": f"Bearer {IAM_TOKEN}"
}
data = {
    "text": text,
    "lang": "ru-RU",
    "voice": "filipp",
    "folderId": FOLDER_ID,
    "format": "oggopus"
}

response = requests.post(url, headers=headers, data=data)

if response.status_code == 200:
    with open("speech.ogg", "wb") as audio_file:
        audio_file.write(response.content)
    print("✅ speech.ogg сохранён")
else:
    print(f"❌ Ошибка Yandex SpeechKit: {response.status_code}")
    print(response.text)
    sys.exit(1)

# === КОНВЕРТАЦИЯ В MP3 ===
if os.path.exists("speech.ogg"):
    try:
        subprocess.run([
            "ffmpeg", "-i", "speech.ogg", "-acodec", "libmp3lame", "speech.mp3"
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✅ speech.mp3 создан")
    except FileNotFoundError:
        print("⚠️ ffmpeg не найден — установите FFmpeg для конвертации в MP3")
    except Exception as e:
        print(f"⚠️ Ошибка конвертации: {e}")

print("\n🎉 Готово! Аудиофайлы: speech.ogg, speech.mp3")