import os
import logging
from typing import Any

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from google import genai
from google.genai import types


# --------------------------------------------------
# НАСТРОЙКИ
# --------------------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("planwise")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

app = FastAPI(
    title="PLANWISE AI API",
    description="AI assistant for architectural drawings",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# GEMINI CLIENT
# --------------------------------------------------

def get_gemini_client():
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="GEMINI_API_KEY не настроен в Render Environment.",
        )

    return genai.Client(api_key=GEMINI_API_KEY)


# --------------------------------------------------
# МОДЕЛИ ЗАПРОСОВ
# --------------------------------------------------

class ChatRequest(BaseModel):
    message: str | None = None
    prompt: str | None = None
    language: str = "ru"
    history: list[dict[str, Any]] = Field(default_factory=list)


# --------------------------------------------------
# ГЛАВНАЯ СТРАНИЦА
# --------------------------------------------------

@app.get("/")
async def root():
    return {
        "name": "PLANWISE AI API",
        "status": "ok",
        "version": "1.0.0",
    }


# --------------------------------------------------
# ПРОВЕРКА СЕРВЕРА
# --------------------------------------------------

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "gemini_configured": bool(GEMINI_API_KEY),
        "model": GEMINI_MODEL,
    }


# --------------------------------------------------
# AI CHAT
# --------------------------------------------------

@app.post("/api/chat")
async def chat(request: ChatRequest):
    message = (request.message or request.prompt or "").strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Введите сообщение.",
        )

    language_names = {
        "ru": "Russian",
        "kk": "Kazakh",
        "kz": "Kazakh",
        "en": "English",
    }

    language = language_names.get(
        request.language.lower(),
        "Russian",
    )

    prompt_parts = [
        (
            "You are PLANWISE AI, an architectural assistant "
            "for architecture students and young architects. "
            "Help with architectural design, floor plans, "
            "building layouts, construction materials, "
            "spatial planning and architectural standards. "
            f"Answer in {language}. "
            "Be clear, practical and structured. "
            "Do not invent measurements or building regulations. "
            "If information is missing, say so."
        )
    ]

    # История диалога
    for item in request.history[-12:]:
        role = str(item.get("role", "user")).lower()
        content = (
            item.get("content")
            or item.get("message")
            or item.get("text")
            or ""
        )

        if not content:
            continue

        if role in ("assistant", "model"):
            role_name = "Assistant"
        else:
            role_name = "User"

        prompt_parts.append(
            f"{role_name}: {str(content)[:4000]}"
        )

    prompt_parts.append(f"User: {message}")
    full_prompt = "\n\n".join(prompt_parts)

    try:
        client = get_gemini_client()

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=full_prompt,
        )

        answer = response.text

        if not answer:
            raise ValueError("Gemini вернул пустой ответ.")

        return {
            "reply": answer,
            "response": answer,
            "answer": answer,
            "status": "success",
        }

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("Ошибка при обращении к Gemini Chat")

        raise HTTPException(
            status_code=502,
            detail=f"Ошибка Gemini API: {str(exc)[:700]}",
        )


# --------------------------------------------------
# АНАЛИЗ ЧЕРТЕЖЕЙ
# --------------------------------------------------

@app.post("/api/analyze")
async def analyze_drawing(
    file: UploadFile = File(...),
    language: str = "ru",
    city: str = "Almaty",
    notes: str = "",
):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Файл не выбран.",
        )

    allowed_types = {
        "image/jpeg",
        "image/png",
        "image/webp",
        "application/pdf",
    }

    content_type = file.content_type or ""

    if content_type not in allowed_types:
        raise HTTPException(
            status_code=415,
            detail="Поддерживаются JPG, PNG, WEBP и PDF.",
        )

    try:
        file_bytes = await file.read()

        if not file_bytes:
            raise HTTPException(
                status_code=400,
                detail="Загруженный файл пуст.",
            )

        if len(file_bytes) > 15 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="Размер файла не должен превышать 15 МБ.",
            )

        language_names = {
            "ru": "Russian",
            "kk": "Kazakh",
            "kz": "Kazakh",
            "en": "English",
        }

        output_language = language_names.get(
            language.lower(),
            "Russian",
        )

        prompt = f"""
You are PLANWISE AI, an expert architectural drawing assistant.

Analyze the uploaded architectural drawing.

City: {city}
Additional user notes: {notes}

Your tasks:

1. Identify the visible rooms and spaces.
2. Describe the functional zoning.
3. Evaluate the connections between rooms.
4. Identify visible planning problems.
5. Check the dimensions only when they are readable.
6. Give practical architectural recommendations.
7. Mention accessibility and circulation issues when visible.
8. Do not invent room dimensions, windows, doors or measurements.
9. Do not claim compliance with a regulation unless you have
   enough information to verify it.
10. Clearly distinguish confirmed observations from assumptions.

Respond in {output_language}.

Structure your answer:

1. GENERAL DESCRIPTION
2. FUNCTIONAL ZONING
3. ROOM AND SPACE ANALYSIS
4. DETECTED PROBLEMS
5. RECOMMENDATIONS
6. CONCLUSION

If some details are unreadable, state that clearly.
"""

        client = get_gemini_client()

        image_part = types.Part.from_bytes(
            data=file_bytes,
            mime_type=content_type,
        )

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=[
                prompt,
                image_part,
            ],
        )

        answer = response.text

        if not answer:
            raise ValueError("Gemini не вернул результат анализа.")

        return {
            "analysis": answer,
            "result": answer,
            "reply": answer,
            "filename": file.filename,
            "status": "success",
        }

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("Ошибка при анализе чертежа")

        raise HTTPException(
            status_code=502,
            detail=f"Ошибка анализа: {str(exc)[:700]}",
        )
