import subprocess
import sys

print("🚀 Запуск генерации медиа...")

# Запуск TTS
print("\n🎙️  Шаг 1: Озвучка текста...")
try:
    result = subprocess.run([sys.executable, "tts.py"], check=True)
    print("✅ Озвучка завершена")
except subprocess.CalledProcessError:
    print("❌ Ошибка при озвучке! Проверь tts.py и text.txt")
    exit(1)

# Запуск ART
print("\n🎨 Шаг 2: Генерация изображения...")
try:
    result = subprocess.run([sys.executable, "art.py"], check=True)
    print("✅ Изображение сгенерировано")
except subprocess.CalledProcessError:
    print("❌ Ошибка при генерации изображения! Проверь art.py и prompt.txt")
    exit(1)

print("\n🎉 Всё готово! Результаты:")
import os
if os.path.exists("speech.ogg"):
    print(" - speech.ogg")
if os.path.exists("image.jpg"):
    print(" - image.jpg")