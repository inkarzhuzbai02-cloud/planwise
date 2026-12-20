import logging
import os
from typing import Optional

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

app = FastAPI(title="PLANWISE AI Backend", version="1.0.0")

# Replace with your exact GitHub Pages origin after deployment if desired.
# During setup, "*" allows the frontend to call the API from GitHub Pages.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


def get_gemini_client():
    if not GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="На сервере не задан GEMINI_API_KEY")
    return genai.Client(api_key=GEMINI_API_KEY)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    language: str = "ru"
    history: list[dict] = Field(default_factory=list)


@app.get("/")
def root():
    return {"name": "PLANWISE AI API", "status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok", "gemini_configured": bool(GEMINI_API_KEY)}


@app.post("/api/chat")
def chat(payload: ChatRequest):
    lang_names = {"ru": "Russian", "kk": "Kazakh", "en": "English"}
    language = lang_names.get(payload.language, "Russian")
    history_text = ""
    for item in payload.history[-10:]:
        role = str(item.get("role", "user")).upper()
        content = str(item.get("content", ""))[:3000]
        if content:
            history_text += f"\n{role}: {content}"
    prompt = f"""
Ты PLANWISE AI, архитектурный ассистент для студентов и специалистов.
Отвечай на языке: {language}.
Помогай с архитектурным проектированием, функциональным зонированием,
планировками, эргономикой, освещением, материалами и предварительными расчётами.
Не выдумывай нормативные требования и точные размеры. Если данных не хватает,
укажи, что именно нужно уточнить. Разделяй общие рекомендации и обязательные нормы.
История диалога:{history_text}
Новый вопрос пользователя: {payload.message}
"""
    try:
        response = get_gemini_client().models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )
        return {"reply": response.text or "Не удалось получить текстовый ответ."}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Ошибка Gemini: {str(exc)[:500]}")


@app.post("/api/analyze")
async def analyze_drawing(
    file: UploadFile = File(...),
    building_type: str = Form("unknown"),
    notes: str = Form(""),
    city: str = Form("Алматы"),
    language: str = Form("ru"),
):
    allowed = {"image/png", "image/jpeg", "image/webp", "application/pdf"}
    if file.content_type not in allowed:
        raise HTTPException(status_code=400, detail="Поддерживаются PNG, JPG, WEBP и PDF.")
    data = await file.read()
    if len(data) > 20 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Файл больше 20 MB.")
    if not data:
        raise HTTPException(status_code=400, detail="Файл пустой.")

    lang_names = {"ru": "Russian", "kk": "Kazakh", "en": "English"}
    language_name = lang_names.get(language, "Russian")
    prompt = f"""
Ты PLANWISE AI, помощник по предварительному архитектурному анализу.
Отвечай на языке {language_name}.
Тип объекта: {building_type}
Город: {city}
Комментарий пользователя: {notes or "нет"}
Проанализируй загруженный чертёж. Дай структурированный ответ:
1. Что удалось распознать на плане.
2. Функциональное зонирование.
3. Связи помещений и маршруты движения.
4. Возможные проблемы или неясные места.
5. Практические рекомендации.
Не придумывай размеры, площади, окна, двери и нормативные нарушения,
если их нельзя уверенно определить по изображению. Отдельно укажи,
что для проверки норм нужны размеры, назначение здания и исходные данные.
"""
    try:
        part = types.Part.from_bytes(data=data, mime_type=file.content_type)
        response = get_gemini_client().models.generate_content(
            model=GEMINI_MODEL,
            contents=[prompt, part],
        )
        return {
            "filename": file.filename,
            "analysis": response.text or "Не удалось получить анализ.",
        }
    except HTTPException:
        raise
   except Exception as exc:
    logging.exception("GEMINI CHAT ERROR")
    raise HTTPException(
        status_code=502,
        detail=f"Ошибка Gemini: {str(exc)[:1000]}"
    )
