# Генерация медиа с помощью Yandex Cloud

Этот проект демонстрирует использование сервисов Yandex Cloud:
- **Yandex SpeechKit** — преобразование текста в речь (TTS)
- **Yandex ART** — генерация изображений по текстовому описанию

Все скрипты работают локально через VS Code и Python.  
Токены хранятся безопасно в `.env`.

## 📁 Структура проекта

- `text.txt` — текст для озвучки
- `prompt.txt` — описание для генерации изображения
- `tts.py` — скрипт озвучки через SpeechKit
- `art.py` — скрипт генерации изображения через Yandex ART
- `generate_media.py` — запускает оба скрипта последовательно
- `speech.ogg` — результат озвучки
- `image.jpg` — результат генерации


---

## ⚙️ Требования

- **Python 3.7+**
- Учётная запись в [Yandex Cloud](https://console.cloud.yandex.ru/)
- Установленный [Yandex Cloud CLI](https://cloud.yandex.ru/docs/cli/quickstart)
- Роль `admin` или `ai.yandex-art.user` в каталоге
- (Опционально) [FFmpeg](https://www.gyan.dev/ffmpeg/builds/) — для конвертации в MP3

---

## 🚀 Как запустить

### 1. Настройка окружения
```powershell
python -m venv venv
venv\Scripts\activate
pip install requests python-dotenv