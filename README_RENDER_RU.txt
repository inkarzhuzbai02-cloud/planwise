PLANWISE AI BACKEND — инструкция

1. Загрузи main.py, requirements.txt и .python-version в КОРЕНЬ репозитория GitHub,
   который подключён к Render (сейчас это inkarzhuzbai02-cloud/planwise).
2. В Render → Web Service → Settings укажи:
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
3. В Render → Environment добавь:
   GEMINI_API_KEY = твой ключ Google AI Studio
   (SUPABASE_URL и SUPABASE_KEY пока оставь, они понадобятся для этапа авторизации)
   GEMINI_MODEL = gemini-2.5-flash
4. Сохрани настройки и запусти Manual Deploy → Deploy latest commit.
5. После успешного запуска открой адрес сервиса Render + /health.
   Должен появиться JSON со status: ok и gemini_configured: true.

ВАЖНО:
- Не добавляй API-ключи в GitHub, HTML или JavaScript.
- Этот первый backend включает Gemini-чат и анализ изображений/PDF.
- Авторизация Supabase и сохранение истории пока не включены в интерфейс.
  Следующим этапом подключим Supabase Auth и таблицу истории.
- CORS временно открыт для проверки. Перед публичным запуском ограничим
  allow_origins адресом твоего GitHub Pages сайта.
