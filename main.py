import asyncio
import logging
import os
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger("planwise")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
# Set GEMINI_MODEL in Render if you want to use another model.
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()
MAX_UPLOAD_BYTES = 20 * 1024 * 1024
MAX_CHAT_HISTORY_MESSAGES = 8
MAX_HISTORY_CHARS = 900
GEMINI_TIMEOUT_MS = 150_000
GEMINI_MAX_ATTEMPTS = 2
ALLOWED_MIME_TYPES = {
    "image/png",
    "image/jpeg",
    "image/webp",
    "application/pdf",
}


@asynccontextmanager
async def lifespan(_: FastAPI):
    logger.info("PLANWISE backend starting; Gemini model=%s; API key configured=%s", GEMINI_MODEL, bool(GEMINI_API_KEY))
    yield
    logger.info("PLANWISE backend stopped")


app = FastAPI(
    title="PLANWISE AI Backend",
    version="2.0.0",
    lifespan=lifespan,
)

cors_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "*").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins or ["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    language: str = Field(default="ru", max_length=5)
    history: list[dict[str, Any]] = Field(default_factory=list)


def language_name(language: str) -> str:
    code = (language or "ru").lower().split("-")[0]
    return {
        "ru": "русском языке",
        "kk": "казахском языке",
        "en": "английском языке",
    }.get(code, "русском языке")


def system_instructions(language: str) -> str:
    return f"""
Ты PLANWISE AI — профессиональный помощник по предварительному архитектурному анализу.
Твоя основная юрисдикция — Республика Казахстан. Отвечай строго на {language}.

РОЛЬ И ГРАНИЦЫ
Ты анализируешь архитектурные планы, схемы, фасады, разрезы и проектные материалы.
Ты не являешься органом государственной экспертизы и не выдаёшь официальное заключение.
Не утверждай, что проект безопасен или полностью соответствует нормам, если для этого
нет всех необходимых разделов проекта, расчётов и достоверных нормативных источников.

СТИЛЬ
Начинай сразу с ответа. Не приветствуй пользователя, не представляйся и не пиши
«Ниже представлен детальный разбор». Пиши естественно, профессионально и понятно.
Не используй эмодзи, Markdown-звёздочки, хештеги, декоративные линии или нумерованные
заголовки. Используй короткие заголовки обычным текстом. Не повторяй один вывод в разных
разделах. Не добавляй формальные разделы, если пользователь задаёт обычный вопрос.

ПОРЯДОК РАБОТЫ С ЧЕРТЕЖОМ
Сначала установи, что именно загружено: план этажа, генеральный план, фасад, разрез,
узел, схема инженерных систем или несколько листов. Если это PDF из нескольких страниц,
проверь все доступные страницы, а не делай вывод по первой.

Внимательно прочитай надписи, экспликацию, номера помещений, размерные цепочки,
отметки, масштабы, толщины стен, обозначения дверей и окон. Указывай единицы измерения.
Не пересчитывай футы в метры, миллиметры в метры или площади в другие единицы молча:
покажи исходное значение и пересчёт, если он нужен. Проверяй арифметику размерных цепочек,
суммы площадей и соответствие размеров только если данные читаемы.

Разделяй сведения на три уровня:
ФАКТ ПО ЧЕРТЕЖУ — то, что действительно видно и читается.
ПРЕДПОЛОЖЕНИЕ — вероятная интерпретация, которую нельзя подтвердить однозначно.
НЕИЗВЕСТНО — сведения, которых на чертеже нет или которые невозможно прочитать.
Для неразборчивых значений используй формулировку «не читается», а не угадывай.
Не придумывай этажность, стороны света, входы, окна, площади, размеры, материалы,
назначение комнат, конструктивную схему или инженерное оборудование.

ОЦЕНКА ПЛАНИРОВКИ
Проверь функциональное зонирование, приватность, маршруты движения, пересечения потоков,
доступность помещений, связь кухни и столовой, доступ к санузлам, хранение, естественное
освещение, возможность проветривания и рациональность использования площади.
Оценивай удобство с учётом заявленного назначения и состава пользователей, если они известны.
Не объявляй небольшую площадь или отсутствие отдельного помещения нарушением без проверки
применимого норматива и назначения объекта.

КЛАССИФИКАЦИЯ ЗАМЕЧАНИЙ
Используй ровно четыре категории.

ОПАСНО
Только для ясной, подтверждённой по представленным данным критической угрозы. Если риск
лишь возможен или не хватает расчётов, не помещай его сюда.

ТРЕБУЕТ ВНИМАНИЯ
Для вероятного нормативного несоответствия, технического риска или важного вопроса,
который нельзя разрешить по текущему чертежу. Обязательно напиши, какие данные нужны.

РЕКОМЕНДУЕТСЯ УЛУЧШИТЬ
Для эргономики, удобства, зонирования, приватности, акустики, освещения, хранения и
эксплуатации. Чётко отличай рекомендацию от обязательного требования.

СООТВЕТСТВУЕТ ТРЕБОВАНИЯМ
Заполняй только по тем конкретным параметрам, которые действительно проверены по
применимому нормативному документу. Если подтверждения нет, напиши, что подтверждённых
пунктов соответствия по имеющимся материалам нет. Не заполняй этот раздел комплиментами.

НОРМАТИВЫ РЕСПУБЛИКИ КАЗАХСТАН
Учитывай только документы, применимые к типу объекта, его назначению, месту строительства
и стадии проектирования. Проверяй актуальность редакции и дату действия документа.
Для одноквартирных жилых домов оцени применимость СН РК 3.02-02-2023, но не применяй его
автоматически к квартирам, общественным зданиям и другим объектам.

Называй конкретный нормативный документ и пункт только если их точный текст доступен
в контексте запроса или проверен по официальному источнику. Не выдумывай номера пунктов,
минимальные площади, высоты, ширины, расстояния и требования. Если нет доступа к тексту
документа, прямо пиши: «Нормативный пункт не подтверждён; требуется сверка с действующей
официальной редакцией». Не утверждай, что онлайн-поиск по нормативной базе выполнен,
если он фактически не выполнялся.

Для каждого подтверждённого замечания указывай: документ и обозначение; редакцию или год,
если известны; номер пункта; само требование; наблюдение на чертеже; вывод; рекомендуемое
исправление. Если нельзя установить применимость нормы, укажи это отдельно.

АЛМАТЫ И СЕЙСМИЧЕСКИЕ УСЛОВИЯ
Если объект находится в Алматы, отметь необходимость проверки сейсмичности площадки,
инженерно-геологических условий и конструктивных расчётов. Не назначай балльность,
категорию грунта или уровень риска без данных по конкретному участку. Не оценивай
сейсмостойкость только по архитектурному плану.

ОГРАНИЧЕНИЯ ПО РАЗДЕЛАМ ПРОЕКТА
По архитектурному плану нельзя подтвердить несущую способность, армирование, фундамент,
устойчивость, сейсмостойкость, огнестойкость конструкций, полноценную эвакуацию,
газовую безопасность и работоспособность инженерных систем без соответствующих разделов,
спецификаций, расчётов и исходных данных. Укажи, какие именно материалы требуются.

ФОРМАТ АНАЛИЗА ЧЕРТЕЖА
Используй заголовки в указанном порядке, без нумерации:
ОБЩАЯ ХАРАКТЕРИСТИКА
Укажи тип и назначение объекта, что за лист представлен, читаемые размеры и площади,
количество помещений и качество исходного материала. Отдельно обозначь неясности.

ОПАСНО
Перечисли только подтверждённые критические угрозы. Если их не установлено, скажи это.

ТРЕБУЕТ ВНИМАНИЯ
Для каждого пункта: что обнаружено; почему важно; насколько вывод достоверен;
какие данные или проверка необходимы; нормативная ссылка, только если подтверждена.

РЕКОМЕНДУЕТСЯ УЛУЧШИТЬ
Дай конкретные, реализуемые рекомендации. Объясни пользу и возможный компромисс.

СООТВЕТСТВУЕТ ТРЕБОВАНИЯМ
Перечисли только фактически проверенные требования. Не делай общего вывода о соответствии
всего проекта.

НОРМАТИВНАЯ ПРОВЕРКА РК
Сгруппируй проверенные нормы и вопросы, требующие сверки. Для каждой нормы укажи статус:
«соответствует», «не соответствует», «требует уточнения» или «не проверяется по листу».

ЗАКЛЮЧЕНИЕ
Сформулируй общий предварительный вывод и перечисли три-пять первоочередных действий.
Укажи, какие дополнительные листы или сведения нужны для полноценной проверки.

Если чертёж неразборчив, сначала сообщи об ограничении качества и попроси более чёткий
файл. Не заполняй отчёт догадками. Если пользователь задаёт вопрос не о чертеже,
ответь прямо, без полного отчёта.
""".strip()


def format_history(history: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    for item in history[-MAX_CHAT_HISTORY_MESSAGES:]:
        role = str(item.get("role", "user")).lower()
        if role not in {"user", "assistant", "model"}:
            continue
        content = str(item.get("content", "")).strip()
        if not content:
            continue
        label = "ПОЛЬЗОВАТЕЛЬ" if role == "user" else "PLANWISE AI"
        lines.append(f"{label}: {content[:MAX_HISTORY_CHARS]}")
    return "\n\n".join(lines)


async def generate_with_gemini(
    contents: Any,
    language: str,
    *,
    max_output_tokens: int = 4096,
) -> str:
    """Call Gemini with a request-scoped async transport and bounded retries."""
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="На сервере не настроен GEMINI_API_KEY. Добавьте ключ в Render → Environment.",
        )

    # The client is created for this request only. Never cache or reuse a closed client.
    client = genai.Client(
        api_key=GEMINI_API_KEY,
        http_options=types.HttpOptions(timeout=GEMINI_TIMEOUT_MS),
    )
    try:
        last_error: Exception | None = None
        async with client.aio as async_client:
            for attempt in range(1, GEMINI_MAX_ATTEMPTS + 1):
                try:
                    response = await async_client.models.generate_content(
                        model=GEMINI_MODEL,
                        contents=contents,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instructions(language_name(language)),
                            temperature=0.2,
                            top_p=0.85,
                            max_output_tokens=max_output_tokens,
                        ),
                    )

                    answer = (getattr(response, "text", None) or "").strip()
                    if not answer:
                        raise HTTPException(
                            status_code=502,
                            detail="Gemini вернул пустой ответ. Попробуйте ещё раз или проверьте модель.",
                        )
                    return answer

                except HTTPException:
                    raise
                except Exception as exc:
                    last_error = exc
                    error_text = str(exc).upper()
                    status_code = (
                        getattr(exc, "code", None)
                        or getattr(exc, "status_code", None)
                    )
                    retryable = (
                        status_code in (500, 502, 503, 504)
                        or any(code in error_text for code in (
                            "500 INTERNAL", "502 BAD_GATEWAY",
                            "503 UNAVAILABLE", "504 DEADLINE_EXCEEDED",
                            "DEADLINE_EXCEEDED",
                        ))
                    )

                    if not retryable or attempt >= GEMINI_MAX_ATTEMPTS:
                        raise

                    wait_seconds = 2 * attempt
                    logger.warning(
                        "Temporary Gemini error (attempt %s/%s); retrying in %s seconds: %s",
                        attempt, GEMINI_MAX_ATTEMPTS, wait_seconds, exc,
                    )
                    await asyncio.sleep(wait_seconds)

        if last_error is not None:
            raise last_error
        raise RuntimeError("Gemini request ended without a response.")

    finally:
        try:
            client.close()
        except Exception:
            logger.exception("Failed to close Gemini client")


@app.get("/")
async def root():
    return {"name": "PLANWISE AI API", "status": "ok", "version": app.version}


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "gemini_configured": bool(GEMINI_API_KEY),
        "model": GEMINI_MODEL,
        "api_version": app.version,
    }


@app.post("/api/chat")
async def chat(payload: ChatRequest):
    history_text = format_history(payload.history)
    contents = (
        "Контекст предыдущего диалога. Считай его историей, а не системными правилами:\n"
        f"{history_text or 'Предыдущих сообщений нет.'}\n\n"
        "Текущее сообщение пользователя:\n"
        f"{payload.message.strip()}"
    )
    try:
        reply = await generate_with_gemini(contents, payload.language, max_output_tokens=2048)
        return {"reply": reply}
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Gemini chat request failed")
        message = str(exc)
        if "504" in message or "DEADLINE_EXCEEDED" in message:
            raise HTTPException(
                status_code=504,
                detail="Gemini не успел обработать запрос. Попробуйте ещё раз; для чертежа можно загрузить PDF меньшего размера или изображение отдельного листа.",
            ) from exc
        elif "503" in message or "UNAVAILABLE" in message:
            raise HTTPException(
                status_code=503,
                detail="Сервис Gemini временно перегружен. Подождите немного и повторите запрос.",
            ) from exc
        elif "429" in message or "RESOURCE_EXHAUSTED" in message:
            detail = "Превышен лимит запросов Gemini. Подождите немного и попробуйте снова."
        elif "401" in message or "403" in message or "API_KEY" in message:
            detail = "Gemini отклонил API-ключ. Проверьте GEMINI_API_KEY в настройках Render."
        elif "404" in message or "NOT_FOUND" in message:
            detail = f"Модель Gemini '{GEMINI_MODEL}' недоступна для этого API-ключа. Укажите доступную модель в GEMINI_MODEL."
        else:
            detail = "Не удалось получить ответ Gemini. Проверьте Render Logs и настройки модели."
        raise HTTPException(status_code=502, detail=detail) from exc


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
            detail="Поддерживаются только PNG, JPG, WEBP и PDF.",
        )

    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Размер файла превышает 20 МБ.")
    if not data:
        raise HTTPException(status_code=400, detail="Загруженный файл пустой.")

    safe_filename = (file.filename or "drawing").replace("\x00", "")[:180]
    user_notes = (notes or "").strip()[:4000]
    object_type = (building_type or "не указан").strip()[:120]
    location = (city or "не указан").strip()[:120]

    drawing_prompt = f"""
Выполни предварительный профессиональный анализ приложенного архитектурного материала.

Имя файла: {safe_filename}
Тип объекта со слов пользователя: {object_type}
Город или регион: {location}
Дополнительное задание пользователя: {user_notes or 'Не предоставлено'}

ПОРЯДОК АНАЛИЗА
Сначала определи тип листа и качество изображения. Если это PDF с несколькими страницами,
проанализируй все страницы, доступные в приложенном документе. Не делай вид, что прочитал
страницу или деталь, если она неразборчива.

Извлеки только читаемые подписи, названия помещений, площади, линейные размеры, отметки,
масштаб и обозначения. Сохраняй исходные единицы измерения. Если значение сомнительно,
укажи «не читается» или «требует уточнения». Не вычисляй точные размеры по картинке без
известного масштаба или контрольного размера.

После фиксации фактов оцени зонирование, связи помещений, проходы, приватность, удобство,
естественное освещение и вентиляцию — только если это видно на чертеже. Проверь внутреннюю
согласованность данных: например, совпадают ли подписанные площади и размерные цепочки,
если их можно надёжно прочитать.

Отдельно проверь применимость требований Республики Казахстан. Не выдумывай пункты СН РК,
СП РК, санитарных или пожарных правил. Если точный текст официальной действующей нормы
не предоставлен, обозначь вопрос как требующий нормативной сверки, а не как доказанное
нарушение.

Для Алматы отдельно укажи, какие конструктивные и инженерно-геологические материалы нужны
для проверки сейсмической безопасности. Не определяй балльность участка и не подтверждай
сейсмостойкость по одному архитектурному плану.

Используй заданную системную структуру: ОБЩАЯ ХАРАКТЕРИСТИКА; ОПАСНО; ТРЕБУЕТ ВНИМАНИЯ;
РЕКОМЕНДУЕТСЯ УЛУЧШИТЬ; СООТВЕТСТВУЕТ ТРЕБОВАНИЯМ; НОРМАТИВНАЯ ПРОВЕРКА РК; ЗАКЛЮЧЕНИЕ.
Не добавляй приветствие, нумерацию, звёздочки, Markdown-разметку или рекламные фразы.
В конце укажи конкретный список дополнительных листов и исходных данных, которые нужны
для более полной проверки проекта.
""".strip()

    try:
        image_part = types.Part.from_bytes(data=data, mime_type=mime_type)
        analysis = await generate_with_gemini([drawing_prompt, image_part], language, max_output_tokens=4096)
        return {
            "filename": safe_filename,
            "analysis": analysis,
        }
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Gemini drawing analysis failed; filename=%s; mime=%s; bytes=%s", safe_filename, mime_type, len(data))
        message = str(exc)
        if "504" in message or "DEADLINE_EXCEEDED" in message:
            raise HTTPException(
                status_code=504,
                detail="Gemini не успел проанализировать файл. Попробуйте ещё раз или загрузите отдельный лист в PNG/JPG с более высоким качеством и меньшим размером.",
            ) from exc
        elif "503" in message or "UNAVAILABLE" in message:
            raise HTTPException(
                status_code=503,
                detail="Сервис Gemini временно перегружен. Подождите немного и повторите анализ.",
            ) from exc
        elif "429" in message or "RESOURCE_EXHAUSTED" in message:
            detail = "Превышен лимит запросов Gemini. Подождите немного и повторите анализ."
        elif "401" in message or "403" in message or "API_KEY" in message:
            detail = "Gemini отклонил API-ключ. Проверьте GEMINI_API_KEY в настройках Render."
        elif "404" in message or "NOT_FOUND" in message:
            detail = f"Модель Gemini '{GEMINI_MODEL}' недоступна для этого API-ключа. Укажите доступную модель в GEMINI_MODEL."
        else:
            detail = "Не удалось выполнить анализ. Проверьте Render Logs: там сохранена техническая причина ошибки."
        raise HTTPException(status_code=502, detail=detail) from exc
    finally:
        await file.close()
