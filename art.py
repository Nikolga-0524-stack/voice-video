import requests
import json
import base64
import time
import sys
from dotenv import load_dotenv
import os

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

# === ЧТЕНИЕ ПРОМПТА ===
try:
    with open("prompt.txt", "r", encoding="utf-8") as f:
        prompt = f.read().strip()
    if not prompt:
        print("❌ Файл prompt.txt пустой!")
        sys.exit(1)
except FileNotFoundError:
    print("❌ Файл prompt.txt не найден!")
    sys.exit(1)

print(f"🎨 Генерирую изображение по описанию:\n«{prompt[:60]}{'...' if len(prompt) > 60 else ''}»\n")

# === ЗАПРОС НА ГЕНЕРАЦИЮ ===
url = "https://llm.api.cloud.yandex.net/foundationModels/v1/imageGenerationAsync"
headers = {
    "Authorization": f"Bearer {IAM_TOKEN}",
    "Content-Type": "application/json"
}
payload = {
    "modelUri": f"art://{FOLDER_ID}/yandex-art/latest",
    "prompt": prompt,
    "generationOptions": {
        "mimeType": "image/jpeg",
        "quality": "normal"
    }
}

response = requests.post(url, headers=headers, json=payload)

if response.status_code != 200:
    print(f"❌ Ошибка при запуске генерации: {response.status_code}")
    print(response.text)
    sys.exit(1)

operation_id = response.json()["id"]
print(f"⏳ Задача создана. Ждём результат... (ID: {operation_id[:10]}...)")

# === ОЖИДАНИЕ РЕЗУЛЬТАТА ===
while True:
    result_resp = requests.get(
        f"https://llm.api.cloud.yandex.net/operations/{operation_id}",
        headers={"Authorization": f"Bearer {IAM_TOKEN}"}
    )
    result_data = result_resp.json()

    if result_data.get("done"):
        if "response" in result_
            image_base64 = result_data["response"]["image"]
            with open("image.jpg", "wb") as f:
                f.write(base64.b64decode(image_base64))
            print("✅ Изображение сохранено как 'image.jpg'")
            break
        else:
            error_msg = result_data.get("error", {}).get("message", "Неизвестная ошибка")
            print(f"❌ Ошибка генерации: {error_msg}")
            sys.exit(1)
    else:
        print("🕒 Генерация в процессе... ждём 5 секунд")
        time.sleep(5)

print("\n🎉 Готово! Файл: image.jpg")