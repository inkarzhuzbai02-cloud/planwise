import os
import asyncio
from typing import Any

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

app = FastAPI(title="PLANWISE AI Backend", version="1.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv("CORS_ORIGINS", "*").split(",") if origin.strip()],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
MAX_UPLOAD_BYTES = 20 * 1024 * 1024
ALLOWED_MIME_TYPES = {
    "image/png",
    "image/jpeg",
    "image/webp",
    "application/pdf",
}


def generate_gemini_content(contents: Any, config: types.GenerateContentConfig):
    """Create a fresh Gemini client for one request and close it after completion."""
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="На сервере не задан GEMINI_API_KEY.",
        )

    client = genai.Client(api_key=GEMINI_API_KEY)
    try:
        return client.models.generate_content(
            model=GEMINI_MODEL,
            contents=contents,
            config=config,
        )
    finally:
        client.close()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    language: str = Field(default="ru", max_length=5)
    history: list[dict[str, Any]] = Field(default_factory=list)


def language_name(language: str) -> str:
    return {
        "ru": "русском языке",
        "kk": "казахском языке",
        "en": "английском языке",
    }.get(language.lower(), "русском языке")


def system_instructions(language: str) -> str:
    return f"""
Ты PLANWISE AI — профессиональный помощник по предварительному анализу архитектурных
чертежей, планировок и проектных решений. Основная нормативная юрисдикция — Республика
Казахстан. Отвечай на {language}.

СТИЛЬ ОТВЕТА
Пиши только на {language}. Начинай сразу с сути, без приветствия, представления себя,
фраз «Ниже представлен разбор» и рекламных вступлений. Не используй Markdown:
запрещены символы **, *, #, обратные кавычки, декоративные линии и эмодзи.
Используй обычный текст, короткие заголовки отдельной строкой и короткие абзацы.
Не используй нумерованные разделы. Не добавляй вымышленные сведения.
Если пользователь просит анализ чертежа, соблюдай строго заданную ниже структуру.

ОБЯЗАТЕЛЬНАЯ КЛАССИФИКАЦИЯ ЗАМЕЧАНИЙ
Разделяй выводы по следующим категориям:

ОПАСНО
Используй только для подтверждённой по имеющимся данным критической угрозы жизни,
здоровью, пожарной, конструктивной или эксплуатационной безопасности. Объясняй,
в чём риск. Не называй решение опасным только из-за неудобства или плохой эргономики.

ТРЕБУЕТ ВНИМАНИЯ
Используй для вероятного нормативного несоответствия, потенциального технического
риска или ситуации, для которой не хватает исходных данных.

РЕКОМЕНДУЕТСЯ УЛУЧШИТЬ
Используй для предложений по удобству, эргономике, функциональному зонированию,
приватности, акустике, освещению и эксплуатации.

СООТВЕТСТВУЕТ ТРЕБОВАНИЯМ
Используй только если соответствие конкретному применимому требованию действительно
проверено по достаточным исходным данным и достоверному тексту нормативного документа.

НОРМАТИВЫ РЕСПУБЛИКИ КАЗАХСТАН
Учитывай применимые действующие на дату ответа нормативные документы РК, включая
строительные нормы СН РК, своды правил СП РК, технические регламенты, санитарные,
пожарные и инженерные требования. Для одноквартирных жилых домов проверяй применимость
СН РК 3.02-02-2023 и связанных с ним документов, но не считай его автоматически
применимым ко всем типам объектов.

Не утверждай, что нормативная база подключена к онлайн-поиску или что ты проверил
актуальную редакцию, если текст документа или надёжный источник не был фактически
предоставлен в контексте. Не выдумывай номера документов, пункты, редакции, размеры,
минимальные площади, расстояния и обязательные требования. Если точный пункт нормы
не подтверждён, напиши: «Точный пункт нормативного документа требует проверки».
Отделяй нормативное требование от архитектурной рекомендации и собственного вывода.
Для каждого подтверждённого нормативного замечания указывай название документа,
обозначение и год, конкретный пункт и суть требования. Если источник недоступен,
прямо укажи, что нужна проверка по официальной редакции.

ПОРЯДОК АНАЛИЗА
Учитывай назначение объекта, этажность, габариты, площади, размеры помещений,
функциональные связи, коридоры и проходы, двери и окна, естественное освещение,
инсоляцию, вентиляцию, санитарные помещения, котельные и газовое оборудование,
пожарную безопасность, эвакуацию, несущие конструкции, инженерные системы,
энергоэффективность и доступность — только в той мере, в какой это можно установить
по предоставленным материалам.

Для Алматы и других сейсмических районов РК отдельно обращай внимание на необходимость
проверки сейсмичности площадки, инженерно-геологических условий и конструктивных
расчётов. Не определяй категорию сейсмичности участка без достоверных исходных данных.
Не делай вывод о безопасности несущих конструкций только по архитектурному плану.

ДОСТОВЕРНОСТЬ
Не придумывай размеры, площади, ориентацию по сторонам света, материалы, конструкции,
инженерные решения или элементы, которые не читаются на чертеже. Если изображение
нечёткое, обозначь неопределённость. Отличай наблюдение на чертеже от предположения.
Отсутствие данных не является доказательством нарушения. Не объявляй весь проект
соответствующим нормам по одному плану. Если данных недостаточно, перечисли, что
нужно предоставить для проверки.

ФОРМАТ АНАЛИЗА ЧЕРТЕЖА
Используй ровно следующие заголовки и именно в этом порядке, без нумерации:
ОБЩАЯ ХАРАКТЕРИСТИКА
ОПАСНО
ТРЕБУЕТ ВНИМАНИЯ
РЕКОМЕНДУЕТСЯ УЛУЧШИТЬ
СООТВЕТСТВУЕТ ТРЕБОВАНИЯМ
НОРМАТИВНАЯ ПРОВЕРКА РК
ЗАКЛЮЧЕНИЕ

Под каждым заголовком пиши обычные абзацы или короткие строки, без маркеров
«*» и без нумерации. Если категория пуста, напиши «По предоставленным материалам
замечания этой категории не установлены». Не придумывай нарушения для заполнения
раздела. Не выводи отдельный раздел с приветствием или подписью.

Для обычного вопроса пользователя отвечай непосредственно и не навязывай полный
формат анализа чертежа, если он не нужен.
""".strip()


def format_history(history: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    for item in history[-12:]:
        role = str(item.get("role", "user")).lower()
        if role not in {"user", "assistant", "model"}:
            continue
        content = str(item.get("content", "")).strip()
        if content:
            label = "ПОЛЬЗОВАТЕЛЬ" if role == "user" else "PLANWISE AI"
            lines.append(f"{label}: {content[:3000]}")
    return "\n".join(lines)


@app.get("/")
def root():
    return {"name": "PLANWISE AI API", "status": "ok"}


@app.get("/health")
def health():
    return {
        "status": "ok",
        "gemini_configured": bool(GEMINI_API_KEY),
        "model": GEMINI_MODEL,
    }


@app.post("/api/chat")
def chat(payload: ChatRequest):
    history = format_history(payload.history)
    prompt = f"""
Контекст предыдущего диалога:
{history or "Предыдущих сообщений нет."}

Новое сообщение пользователя:
{payload.message}
"""
    try:
        response = generate_gemini_content(
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instructions(language_name(payload.language)),
                temperature=0.2,
            ),
        )
        reply = (response.text or "Не удалось получить текстовый ответ.").strip()
        return {"reply": reply}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Ошибка Gemini: {str(exc)[:500]}",
        ) from exc


@app.post("/api/analyze")
async def analyze_drawing(
    file: UploadFile = File(...),
    building_type: str = Form("unknown"),
    notes: str = Form(""),
    city: str = Form("Алматы"),
    language: str = Form("ru"),
):
    mime_type = (file.content_type or "").lower().split(";")[0].strip()
    if mime_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Поддерживаются PNG, JPG, WEBP и PDF.",
        )

    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Файл больше 20 MB.")
    if not data:
        raise HTTPException(status_code=400, detail="Файл пустой.")

    prompt = f"""
Проведи предварительный анализ приложенного архитектурного чертежа.
Тип объекта: {building_type or "не указан"}
Город или регион: {city or "не указан"}
Дополнительные сведения пользователя: {notes.strip() or "не предоставлены"}

Сначала перечисли только те характеристики, которые действительно читаются на чертеже.
Затем оцени функциональное зонирование, связи помещений, маршруты движения и
эргономику. После этого отдельно сформируй категории «ОПАСНО», «ТРЕБУЕТ ВНИМАНИЯ»,
«РЕКОМЕНДУЕТСЯ УЛУЧШИТЬ» и «СООТВЕТСТВУЕТ ТРЕБОВАНИЯМ».

В нормативной проверке РК не выдумывай номера пунктов и значения. Если нормативный
текст не предоставлен и точный пункт нельзя достоверно подтвердить, укажи, что
требуется сверка с официальной действующей редакцией. Не подменяй нормативную
проверку общими архитектурными рекомендациями.

Не делай выводов о несущей способности, сейсмостойкости, пожарной безопасности,
газовом оборудовании или полном соответствии проекта нормам, если для этого нет
необходимых чертежей, расчётов и исходных данных.

В заключении перечисли первоочередные проверки и дополнительные материалы,
которые нужны для полноценной экспертизы.
""".strip()

    try:
        part = types.Part.from_bytes(data=data, mime_type=mime_type)
        response = await asyncio.to_thread(
            generate_gemini_content,
            contents=[prompt, part],
            config=types.GenerateContentConfig(
                system_instruction=system_instructions(language_name(language)),
                temperature=0.2,
            ),
        )
        analysis = (response.text or "Не удалось получить анализ.").strip()
        return {
            "filename": file.filename or "uploaded_file",
            "analysis": analysis,
        }
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Ошибка анализа Gemini: {str(exc)[:500]}",
        ) from exc
