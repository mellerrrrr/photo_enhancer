# Photo Enhancer

Веб-приложение для улучшения качества и разрешения фотографий, сфокусированное на обработке лиц и повышении детализации фона. Работает локально, результаты сохраняются в базу данных SQLite.

## Технологический стек
- **Backend:** Python, FastAPI, OpenCV, SQLite, PyTorch
- **ML Модели:** GFPGAN (улучшение деталей лиц), Real-ESRGAN (апскейл фона)
- **Frontend:** Ванильный HTML, CSS, JavaScript (интерактивный слайдер сравнения "до/после")

## Установка и запуск

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/mellerrrrr/photo_enhancer.git
   cd photo_enhancer
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv .venv
   # Для Windows:
   .venv\Scripts\activate
   # Для macOS/Linux:
   source .venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Запуск сервера:**
   ```bash
   uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
   ```

5. **Использование:**
   Откройте в браузере [http://localhost:8000](http://localhost:8000), загрузите фотографию и дождитесь обработки.

---

# Photo Enhancer (English)

A web application for enhancing photo quality and resolution, focusing on face restoration and background upscaling. Works locally, saving processed results to a SQLite database.

## Tech Stack
- **Backend:** Python, FastAPI, OpenCV, SQLite, PyTorch
- **ML Models:** GFPGAN (face restoration), Real-ESRGAN (background upscaling)
- **Frontend:** Vanilla HTML, CSS, JavaScript (interactive "before/after" comparison slider)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mellerrrrr/photo_enhancer.git
   cd photo_enhancer
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # For Windows:
   .venv\Scripts\activate
   # For macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the server:**
   ```bash
   uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
   ```

5. **Usage:**
   Open [http://localhost:8000](http://localhost:8000) in your browser, upload an image, and wait for processing.
