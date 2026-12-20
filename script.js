const translations = {
  ru: {
    workspace:"РАБОЧЕЕ ПРОСТРАНСТВО",navHome:"Главная",navAnalyzer:"Анализ чертежей",navAssistant:"AI-архитектор",navEstimate:"Материалы и смета",navScale:"Масштабы",navHistory:"История проектов",
    needHelp:"Нужна помощь?",helpText:"Спроси AI-архитектора о своём проекте.",askAssistant:"Спросить ассистента",freePlan:"Бесплатный план",
    welcomeBack:"ТВОЁ АРХИТЕКТУРНОЕ ПРОСТРАНСТВО",hello:"Проектируй с умом.<br><span>Создавай смелее.</span>",
    homeSubtitle:"Все инструменты для архитектурных идей, планировок и расчётов в одном месте.",
    heroTitle:"Твоя идея. Наш интеллект.<br>Точный следующий шаг.",
    heroText:"Загрузи план, опиши задачу или рассчитай материалы. Начни проект прямо сейчас.",
    startAnalysis:"Начать анализ",quickTools:"Быстрые инструменты",quickText:"Выбери, с чего хочешь начать",allTools:"Все инструменты",
    toolAnalysis:"Анализ чертежа",toolAnalysisDesc:"Проверь планировку с помощью ИИ",
    toolAssistant:"AI Design Assistant",toolAssistantDesc:"Обсуди архитектурную идею",
    toolEstimate:"Расчёт сметы",toolEstimateDesc:"Оцени бюджет и материалы",
    toolScale:"Конвертер масштаба",toolScaleDesc:"Переведи размеры чертежа",
    recentProjects:"Последние проекты",recentText:"Твои недавние действия появятся здесь",
    viewAll:"Посмотреть все ↗",emptyTitle:"Пока здесь пусто",
    emptyText:"Загрузи первый чертёж, чтобы начать историю проектов.",uploadFirst:"Загрузить чертёж",
    designTip:"СОВЕТ ПО ДИЗАЙНУ",tipTitle:"Хорошая планировка начинается с логики движения.",
    tipText:"Продумай связи между общественными и приватными зонами до того, как начнёшь детальную проработку помещений.",
    analyzerTitle:"Анализ <span>чертежей</span>",analyzerSubtitle:"Загрузи архитектурный план и подготовь его к AI-анализу.",
    uploadDrawing:"Загрузка чертежа",uploadHint:"Поддерживаются изображения и PDF",
    dropTitle:"Перетащи файл сюда",dropOr:"или <u>выбери на устройстве</u>",
    buildingType:"Тип объекта",apartment:"Квартира",house:"Индивидуальный жилой дом",
    publicBuilding:"Общественное здание",other:"Другое",
    notesLabel:"Комментарий к проекту",
    notesPlaceholder:"Например: проверь удобство зонирования и связи помещений...",
    analyzeButton:"Начать анализ",demoNote:"Файл отправляется на сервер для анализа с помощью Gemini AI.",
    whatCheck:"Что будет проверять AI?",checkZones:"Функциональное зонирование",
    checkZonesDesc:"Логика расположения помещений",checkConnections:"Связи помещений",
    checkConnectionsDesc:"Удобство маршрутов и проходов",checkAreas:"Площади и пропорции",
    checkAreasDesc:"Анализ размеров помещений",checkAdvice:"Рекомендации",
    checkAdviceDesc:"Идеи для улучшения планировки",
    privacyText:"Файл отправляется на сервер для обработки.",
    demoResult:"Результат анализа",demoResultText:"Отчёт PLANWISE AI",
    resultReady:"Анализ завершён",resultExplain:"Результаты анализа появятся здесь.",
    assistantTitle:"AI Design <span>Assistant</span>",
    assistantSubtitle:"Архитектурный собеседник для идей, планировок и проектных решений.",
    demoAssistant:"AI-ассистент онлайн",
    assistantGreeting:"Привет! Я твой AI-архитектор.",
    assistantGreetingText:"Расскажи, над каким проектом работаешь. Помогу с концепцией, функциональным зонированием, планировкой и архитектурными решениями.",
    chatPlaceholder:"Напиши свой вопрос...",
    chatDemoNote:"Ответы генерирует Gemini AI.",
    estimateTitle:"Материалы <span>и смета</span>",
    estimateSubtitle:"Быстрая предварительная оценка площади и бюджета помещения.",
    roomParameters:"Параметры помещения",roomParametersText:"Введи размеры и выбери тип отделки",
    lengthLabel:"Длина, м",widthLabel:"Ширина, м",heightLabel:"Высота, м",
    finishLabel:"Уровень отделки",calculate:"Рассчитать",
    floorArea:"Площадь пола",wallArea:"Площадь стен",budgetEstimate:"Ориентировочный бюджет",
    estimateDisclaimer:"Оценка условная и не является коммерческой сметой. Цены нужно уточнить по региону и поставщикам.",
    scaleTitle:"Конвертер <span>масштаба</span>",
    scaleSubtitle:"Переводи реальные размеры в размеры на чертеже и обратно.",
    scaleCalculator:"Расчёт масштаба",scaleCalculatorText:"Укажи масштаб и известный размер",
    scaleLabel:"Масштаб",realSize:"Реальный размер, м",
    drawingSize:"Размер на чертеже",scaleFormula:"Реальный размер ÷ масштаб × 100",
    drawingSizeInput:"Или размер на чертеже, см",realSizeResult:"Реальный размер",
    historyTitle:"История <span>проектов</span>",
    historySubtitle:"Все недавние действия и сохранённые результаты в одном месте.",
    yourProjects:"Твои проекты",historyStorage:"История хранится в текущей сессии браузера.",
    clearHistory:"Очистить историю",historyEmpty:"История пока пуста",
    historyEmptyText:"После первых действий здесь появятся твои проекты.",
    footerText:"Создано для нового поколения архитекторов"
  },

  kk: {
    workspace:"ЖҰМЫС КЕҢІСТІГІ",navHome:"Басты бет",navAnalyzer:"Сызбаларды талдау",
    navAssistant:"AI-сәулетші",navEstimate:"Материалдар мен смета",
    navScale:"Масштаб",navHistory:"Жобалар тарихы",
    needHelp:"Көмек керек пе?",helpText:"Жобаңа қатысты AI-сәулетшіден сұра.",
    askAssistant:"Ассистенттен сұрау",freePlan:"Тегін жоспар",
    welcomeBack:"СЕНІҢ СӘУЛЕТТІК КЕҢІСТІГІҢ",
    hello:"Ақылды жобала.<br><span>Батыл идея жаса.</span>",
    homeSubtitle:"Сәулеттік идеялар, жоспарлар және есептеулерге арналған құралдар бір жерде.",
    heroTitle:"Сенің идеяң. Біздің интеллект.<br>Келесі нақты қадам.",
    heroText:"Жоспарды жүкте, тапсырманы сипатта немесе материалдарды есепте.",
    startAnalysis:"Талдауды бастау",quickTools:"Жылдам құралдар",
    quickText:"Неден бастағың келетінін таңда",allTools:"Барлық құралдар",
    toolAnalysis:"Сызбаны талдау",toolAnalysisDesc:"Жоспарды AI көмегімен тексер",
    toolAssistant:"AI Design Assistant",toolAssistantDesc:"Сәулеттік идеяны талқыла",
    toolEstimate:"Сметаны есептеу",toolEstimateDesc:"Бюджет пен материалдарды бағала",
    toolScale:"Масштаб конвертері",toolScaleDesc:"Сызба өлшемдерін түрлендір",
    recentProjects:"Соңғы жобалар",recentText:"Соңғы әрекеттерің осында көрінеді",
    viewAll:"Барлығын көру ↗",emptyTitle:"Әзірге бос",
    emptyText:"Жобалар тарихын бастау үшін алғашқы сызбаңды жүкте.",
    uploadFirst:"Сызбаны жүктеу",designTip:"ДИЗАЙН КЕҢЕСІ",
    tipTitle:"Жақсы жоспарлау қозғалыс логикасынан басталады.",
    tipText:"Қоғамдық және жеке аймақтардың байланысын ойластыр.",
    analyzerTitle:"Сызбаларды <span>талдау</span>",
    analyzerSubtitle:"Сәулеттік жоспарды жүктеп, AI талдауына дайында.",
    uploadDrawing:"Сызбаны жүктеу",uploadHint:"Суреттер мен PDF қолдау табады",
    dropTitle:"Файлды осында сүйреп әкел",
    dropOr:"немесе <u>құрылғыдан таңда</u>",
    buildingType:"Нысан түрі",apartment:"Пәтер",house:"Жеке тұрғын үй",
    publicBuilding:"Қоғамдық ғимарат",other:"Басқа",
    notesLabel:"Жобаға түсініктеме",
    notesPlaceholder:"Мысалы: аймақтарға бөлуді және бөлмелер байланысын тексер...",
    analyzeButton:"Талдауды бастау",demoNote:"Файл Gemini AI арқылы талдау үшін серверге жіберіледі.",
    whatCheck:"AI нені тексереді?",checkZones:"Функционалдық аймақтау",
    checkZonesDesc:"Бөлмелердің орналасу логикасы",
    checkConnections:"Бөлмелер байланысы",
    checkConnectionsDesc:"Қозғалыс жолдары мен өтпелер",
    checkAreas:"Аудандар мен пропорциялар",
    checkAreasDesc:"Бөлме өлшемдерін талдау",
    checkAdvice:"Ұсыныстар",checkAdviceDesc:"Жоспарды жақсарту идеялары",
    privacyText:"Файл өңдеу үшін серверге жіберіледі.",
    demoResult:"Талдау нәтижесі",demoResultText:"PLANWISE AI есебі",
    resultReady:"Талдау аяқталды",resultExplain:"Талдау нәтижелері осында шығады.",
    assistantTitle:"AI Design <span>Assistant</span>",
    assistantSubtitle:"Сәулеттік идеялар мен жобалық шешімдерге арналған көмекші.",
    demoAssistant:"AI көмекші онлайн",
    assistantGreeting:"Сәлем! Мен сенің AI-сәулетшіңмін.",
    assistantGreetingText:"Жобаңа қатысты сұрақтарыңды қой.",
    chatPlaceholder:"Сұрағыңды жаз...",
    chatDemoNote:"Жауаптарды Gemini AI жасайды.",
    estimateTitle:"Материалдар <span>мен смета</span>",
    estimateSubtitle:"Бөлме ауданы мен бюджетін алдын ала есептеу.",
    roomParameters:"Бөлме параметрлері",roomParametersText:"Өлшемдерді енгіз",
    lengthLabel:"Ұзындығы, м",widthLabel:"Ені, м",heightLabel:"Биіктігі, м",
    finishLabel:"Әрлеу деңгейі",calculate:"Есептеу",
    floorArea:"Еден ауданы",wallArea:"Қабырға ауданы",
    budgetEstimate:"Болжамды бюджет",
    estimateDisclaimer:"Есеп шартты болып саналады.",
    scaleTitle:"Масштаб <span>конвертері</span>",
    scaleSubtitle:"Нақты өлшемдерді сызба өлшеміне түрлендір.",
    scaleCalculator:"Масштаб есебі",scaleCalculatorText:"Масштаб пен өлшемді енгіз",
    scaleLabel:"Масштаб",realSize:"Нақты өлшем, м",
    drawingSize:"Сызбадағы өлшем",scaleFormula:"Нақты өлшем ÷ масштаб × 100",
    drawingSizeInput:"Сызбадағы өлшем, см",realSizeResult:"Нақты өлшем",
    historyTitle:"Жобалар <span>тарихы</span>",
    historySubtitle:"Соңғы әрекеттер мен нәтижелер.",
    yourProjects:"Сенің жобаларың",historyStorage:"Тарих браузерде сақталады.",
    clearHistory:"Тарихты тазалау",historyEmpty:"Тарих әзірге бос",
    historyEmptyText:"Жобаларың осында шығады.",
    footerText:"Сәулетшілердің жаңа буыны үшін жасалған"
  },

  en: {
    workspace:"WORKSPACE",navHome:"Home",navAnalyzer:"Drawing analysis",
    navAssistant:"AI Architect",navEstimate:"Materials & estimate",
    navScale:"Scale converter",navHistory:"Project history",
    needHelp:"Need a hand?",helpText:"Ask your AI architect about your project.",
    askAssistant:"Ask assistant",freePlan:"Free plan",
    welcomeBack:"YOUR ARCHITECTURE WORKSPACE",
    hello:"Design with clarity.<br><span>Create with confidence.</span>",
    homeSubtitle:"Tools for architectural ideas, floor plans and calculations.",
    heroTitle:"Your idea. Our intelligence.<br>Your next clear step.",
    heroText:"Upload a plan, describe a task or estimate materials.",
    startAnalysis:"Start analysis",quickTools:"Quick tools",
    quickText:"Choose where you want to begin",allTools:"All tools",
    toolAnalysis:"Drawing analysis",toolAnalysisDesc:"Review a floor plan with AI",
    toolAssistant:"AI Design Assistant",toolAssistantDesc:"Explore an architectural idea",
    toolEstimate:"Cost estimate",toolEstimateDesc:"Estimate budget and materials",
    toolScale:"Scale converter",toolScaleDesc:"Convert drawing dimensions",
    recentProjects:"Recent projects",recentText:"Your recent activity will appear here",
    viewAll:"View all ↗",emptyTitle:"Nothing here yet",
    emptyText:"Upload your first drawing to start your project history.",
    uploadFirst:"Upload a drawing",designTip:"DESIGN TIP",
    tipTitle:"A good floor plan starts with circulation logic.",
    tipText:"Think through the connections between public and private zones.",
    analyzerTitle:"Drawing <span>analysis</span>",
    analyzerSubtitle:"Upload an architectural plan for AI analysis.",
    uploadDrawing:"Upload a drawing",uploadHint:"Images and PDF are supported",
    dropTitle:"Drop your file here",dropOr:"or <u>browse your device</u>",
    buildingType:"Building type",apartment:"Apartment",
    house:"Individual house",publicBuilding:"Public building",other:"Other",
    notesLabel:"Project notes",
    notesPlaceholder:"For example: review zoning and room connections...",
    analyzeButton:"Start analysis",demoNote:"Your file is sent to the server for Gemini AI analysis.",
    whatCheck:"What will AI review?",checkZones:"Functional zoning",
    checkZonesDesc:"Logic of room arrangement",checkConnections:"Room connections",
    checkConnectionsDesc:"Circulation and access routes",
    checkAreas:"Areas and proportions",checkAreasDesc:"Room dimension review",
    checkAdvice:"Recommendations",checkAdviceDesc:"Ideas to improve the layout",
    privacyText:"Your file is sent to the server for processing.",
    demoResult:"Analysis result",demoResultText:"PLANWISE AI report",
    resultReady:"Analysis completed",resultExplain:"Your analysis will appear here.",
    assistantTitle:"AI Design <span>Assistant</span>",
    assistantSubtitle:"An architectural partner for ideas and design decisions.",
    demoAssistant:"AI assistant online",
    assistantGreeting:"Hello! I'm your AI architect.",
    assistantGreetingText:"Tell me what you're working on.",
    chatPlaceholder:"Type your question...",
    chatDemoNote:"Replies are generated by Gemini AI.",
    estimateTitle:"Materials <span>& estimate</span>",
    estimateSubtitle:"A preliminary estimate of room area and budget.",
    roomParameters:"Room parameters",roomParametersText:"Enter dimensions",
    lengthLabel:"Length, m",widthLabel:"Width, m",heightLabel:"Height, m",
    finishLabel:"Finish level",calculate:"Calculate",
    floorArea:"Floor area",wallArea:"Wall area",
    budgetEstimate:"Estimated budget",
    estimateDisclaimer:"This is an indicative estimate.",
    scaleTitle:"Scale <span>converter</span>",
    scaleSubtitle:"Convert real dimensions to drawing dimensions.",
    scaleCalculator:"Scale calculation",
    scaleCalculatorText:"Enter a scale and dimension",
    scaleLabel:"Scale",realSize:"Real size, m",
    drawingSize:"Drawing size",scaleFormula:"Real size ÷ scale × 100",
    drawingSizeInput:"Drawing size, cm",realSizeResult:"Real size",
    historyTitle:"Project <span>history</span>",
    historySubtitle:"Your recent actions and saved results.",
    yourProjects:"Your projects",historyStorage:"History is stored in your browser.",
    clearHistory:"Clear history",historyEmpty:"No history yet",
    historyEmptyText:"Your projects will appear here.",
    footerText:"Made for the next generation of architects"
  }
};

const API_URL = "https://planwise-1-j5hy.onrender.com";

let currentLang = "ru";
let selectedFile = null;
let isAnalyzing = false;
let isChatLoading = false;
let chatHistory = [];
let historyItems = [];

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

const pageNames = {
  home: { ru: "Главная", kk: "Басты бет", en: "Home" },
  analyzer: { ru: "Анализ чертежей", kk: "Сызбаларды талдау", en: "Drawing analysis" },
  assistant: { ru: "AI-архитектор", kk: "AI-сәулетші", en: "AI Architect" },
  estimate: { ru: "Материалы и смета", kk: "Материалдар мен смета", en: "Materials & estimate" },
  scale: { ru: "Масштабы", kk: "Масштаб", en: "Scale converter" },
  history: { ru: "История проектов", kk: "Жобалар тарихы", en: "Project history" }
};

function toast(message) {
  const el = $("#toast");
  if (!el) return;

  el.textContent = message;
  el.classList.add("show");

  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => {
    el.classList.remove("show");
  }, 2600);
}

function go(page) {
  const target = $("#page-" + page);
  if (!target) return;

  $$(".page").forEach(p => p.classList.remove("active"));
  target.classList.add("active");

  $$(".nav-item").forEach(b => {
    b.classList.toggle("active", b.dataset.page === page);
  });

  const crumb = $("#pageCrumb");
  if (crumb) {
    crumb.textContent = pageNames[page]?.[currentLang] || page;
  }

  $("#sidebar")?.classList.remove("open");

  window.scrollTo({ top: 0, behavior: "smooth" });
}

$$("[data-page]").forEach(button => {
  button.addEventListener("click", e => {
    e.preventDefault();
    go(button.dataset.page);
  });
});

$$("[data-go]").forEach(button => {
  button.addEventListener("click", () => go(button.dataset.go));
});

$("#mobileMenu")?.addEventListener("click", () => {
  $("#sidebar")?.classList.toggle("open");
});

function setLanguage(lang) {
  if (!translations[lang]) return;

  currentLang = lang;
  document.documentElement.lang = lang;

  $$("[data-i18n]").forEach(el => {
    const key = el.dataset.i18n;
    if (translations[lang][key]) {
      el.innerHTML = translations[lang][key];
    }
  });

  $$("[data-i18n-placeholder]").forEach(el => {
    const key = el.dataset.i18nPlaceholder;
    if (translations[lang][key]) {
      el.placeholder = translations[lang][key];
    }
  });

  const active = $(".page.active");
  if (active) {
    const page = active.id.replace("page-", "");
    $("#pageCrumb").textContent = pageNames[page]?.[lang] || "";
  }

  renderHistory();
}

$("#languageSelect")?.addEventListener("change", e => {
  setLanguage(e.target.value);
});

const dateElement = $("#todayDate");

if (dateElement) {
  dateElement.textContent = new Intl.DateTimeFormat("ru-RU", {
    day: "numeric",
    month: "long",
    year: "numeric"
  }).format(new Date());
}

const fileInput = $("#fileInput");
const dropzone = $("#dropzone");

function showFile(file) {
  if (!file) return;

  const valid = /\.(png|jpe?g|webp|pdf)$/i.test(file.name);

  if (!valid) {
    toast("Поддерживаются PNG, JPG, WEBP и PDF");
    return;
  }

  if (file.size > 20 * 1024 * 1024) {
    toast("Файл больше 20 MB");
    return;
  }

  selectedFile = file;

  $("#fileName").textContent = file.name;
  $("#fileSize").textContent = (file.size / 1024).toFixed(1) + " KB";

  $("#filePreview").hidden = false;
  dropzone.hidden = true;
}

fileInput?.addEventListener("change", e => {
  showFile(e.target.files[0]);
});

$("#removeFile")?.addEventListener("click", () => {
  selectedFile = null;
  fileInput.value = "";
  $("#filePreview").hidden = true;
  dropzone.hidden = false;
});

["dragenter", "dragover"].forEach(eventName => {
  dropzone?.addEventListener(eventName, e => {
    e.preventDefault();
    dropzone.classList.add("dragover");
  });
});

["dragleave", "drop"].forEach(eventName => {
  dropzone?.addEventListener(eventName, e => {
    e.preventDefault();
    dropzone.classList.remove("dragover");
  });
});

dropzone?.addEventListener("drop", e => {
  showFile(e.dataTransfer.files[0]);
});

function escapeHTML(value) {
  return String(value).replace(/[&<>"']/g, char => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  }[char]));
}

function addHistory(title, detail) {
  historyItems.unshift({
    title,
    detail,
    time: new Date().toLocaleString(
      currentLang === "ru" ? "ru-RU" :
      currentLang === "kk" ? "kk-KZ" : "en-US",
      {
        day: "numeric",
        month: "short",
        hour: "2-digit",
        minute: "2-digit"
      }
    )
  });

  historyItems = historyItems.slice(0, 30);
  renderHistory();
}

function renderHistory() {
  const target = $("#historyList");
  if (!target) return;

  const recent = historyItems.slice(0, 3);
  const homePanel = $(".recent-panel");

  if (!historyItems.length) {
    target.innerHTML = `
      <div class="empty-state">
        <div class="empty-illustration"><span>◷</span></div>
        <strong>${translations[currentLang].historyEmpty}</strong>
        <p>${translations[currentLang].historyEmptyText}</p>
      </div>
    `;

    if (homePanel) {
      const empty = homePanel.querySelector(".empty-state");
      if (empty) empty.style.display = "";
    }
    return;
  }

  target.innerHTML = historyItems.map(item => `
    <div class="history-entry">
      <span class="history-entry-icon">✧</span>
      <div class="history-entry-copy">
        <b>${escapeHTML(item.title)}</b>
        <small>${escapeHTML(item.detail)}</small>
      </div>
      <time>${escapeHTML(item.time)}</time>
    </div>
  `).join("");

  if (homePanel) {
    const empty = homePanel.querySelector(".empty-state");
    if (empty) {
      empty.innerHTML = recent.map(item => `
        <div class="history-entry">
          <span class="history-entry-icon">✧</span>
          <div class="history-entry-copy">
            <b>${escapeHTML(item.title)}</b>
            <small>${escapeHTML(item.detail)}</small>
          </div>
          <time>${escapeHTML(item.time)}</time>
        </div>
      `).join("");
    }
  }
}

$("#clearHistory")?.addEventListener("click", () => {
  historyItems = [];
  renderHistory();
  toast("История очищена");
});

$("#analyzeButton")?.addEventListener("click", async () => {
  if (!selectedFile) {
    toast("Сначала загрузи чертёж");
    return;
  }

  if (isAnalyzing) return;

  const button = $("#analyzeButton");
  const resultPanel = $("#resultPanel");

  if (!button || !resultPanel) return;

  const originalText = button.innerHTML;

  const formData = new FormData();
  formData.append("file", selectedFile);
  formData.append("language", currentLang);
  formData.append("city", $("#citySelect")?.value || "");
  formData.append("notes", $("#projectNotes")?.value || "");

  isAnalyzing = true;
  button.disabled = true;
  button.textContent = "Gemini AI анализирует чертёж...";

  resultPanel.hidden = false;
  resultPanel.innerHTML = `
    <div class="panel-heading">
      <div>
        <h2>PLANWISE AI</h2>
        <p>${escapeHTML(selectedFile.name)}</p>
      </div>
      <span class="result-badge">ANALYZING</span>
    </div>
    <div class="result-content">
      <p>Изучаем чертёж. Подожди...</p>
    </div>
  `;

  resultPanel.scrollIntoView({
    behavior: "smooth",
    block: "nearest"
  });

  try {
    const response = await fetch(`${API_URL}/api/analyze`, {
      method: "POST",
      body: formData
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Ошибка анализа");
    }

    const answer =
      data.analysis ||
      data.result ||
      data.reply ||
      data.answer;

    if (!answer) {
      throw new Error("Gemini не вернул результат");
    }

    const result = typeof answer === "string"
      ? answer
      : JSON.stringify(answer, null, 2);

    resultPanel.innerHTML = `
      <div class="panel-heading">
        <div>
          <h2>Результат PLANWISE AI</h2>
          <p>${escapeHTML(selectedFile.name)}</p>
        </div>
        <span class="result-badge">AI ANALYSIS</span>
      </div>
      <div class="ai-analysis-result"></div>
    `;

    const resultText = $(".ai-analysis-result", resultPanel);
    resultText.textContent = result;
    resultText.style.whiteSpace = "pre-wrap";
    resultText.style.lineHeight = "1.8";
    resultText.style.padding = "20px";

    addHistory("AI-анализ: " + selectedFile.name, "Анализ архитектурного чертежа");

    toast("Анализ успешно завершён!");

  } catch (error) {
    console.error("Ошибка анализа:", error);

    resultPanel.innerHTML = `
      <div class="panel-heading">
        <h2>Ошибка анализа</h2>
      </div>
      <p class="demo-note"></p>
    `;

    $(".demo-note", resultPanel).textContent = error.message;
    toast("Не удалось проанализировать чертёж");

  } finally {
    isAnalyzing = false;
    button.disabled = false;
    button.innerHTML = originalText;
  }
});

const chatForm = $("#chatForm");
const chatInput = $("#chatInput");
const messages = $("#chatMessages");

function addMessage(text, type) {
  if (!messages) return null;

  const row = document.createElement("div");
  row.className = `message ${type}-message`;

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = type === "user" ? "A" : "✳";

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;

  row.append(avatar, bubble);
  messages.append(row);
  messages.scrollTop = messages.scrollHeight;

  return bubble;
}

function setChatLoading(loading) {
  isChatLoading = loading;

  const button = chatForm?.querySelector("button");

  if (button) {
    button.disabled = loading;
    button.textContent = loading ? "…" : "↑";
  }

  if (chatInput) chatInput.disabled = loading;
}

async function sendChatMessage(question) {
  if (isChatLoading) return;

  const q = String(question || "").trim();
  if (!q) return;

  addMessage(q, "user");
  chatInput.value = "";

  setChatLoading(true);

  const loadingBubble = addMessage(
    currentLang === "kk" ? "Жауап дайындалуда..." :
    currentLang === "en" ? "Thinking..." :
    "PLANWISE AI думает...",
    "assistant"
  );

  try {
    const response = await fetch(`${API_URL}/api/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        message: q,
        language: currentLang,
        history: chatHistory
      })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Ошибка AI");
    }

    const answer = data.reply || data.response || data.answer;

    if (!answer) {
      throw new Error("AI вернул пустой ответ");
    }

    loadingBubble.textContent = answer;

    chatHistory.push(
      { role: "user", content: q },
      { role: "assistant", content: answer }
    );

    chatHistory = chatHistory.slice(-24);

    addHistory("Вопрос AI-архитектору", q.slice(0, 70));

  } catch (error) {
    console.error("Ошибка чата:", error);
    loadingBubble.textContent = "Ошибка подключения: " + error.message;
    toast("Не удалось получить ответ от AI");

  } finally {
    setChatLoading(false);
    chatInput.focus();
  }
}

chatForm?.addEventListener("submit", async e => {
  e.preventDefault();
  await sendChatMessage(chatInput.value);
});

$$(".suggestions button").forEach(button => {
  button.addEventListener("click", () => {
    sendChatMessage(button.dataset.prompt);
  });
});

function calculateEstimate() {
  const length = Number($("#roomLength")?.value);
  const width = Number($("#roomWidth")?.value);
  const height = Number($("#roomHeight")?.value);

  if (!(length > 0 && width > 0 && height > 0)) {
    toast("Введи корректные размеры");
    return;
  }

  const floorArea = length * width;
  const wallArea = 2 * (length + width) * height;

  const rates = {
    basic: 45000,
    standard: 75000,
    premium: 125000
  };

  const finish = $("#finishType")?.value || "standard";
  const budget = floorArea * (rates[finish] || rates.standard);

  $("#areaResult").textContent = floorArea.toFixed(1) + " м²";
  $("#wallResult").textContent = wallArea.toFixed(1) + " м²";
  $("#budgetResult").textContent =
    Math.round(budget).toLocaleString("ru-RU") + " ₸";

  addHistory(
    "Расчёт сметы",
    `${floorArea.toFixed(1)} м² · ${Math.round(budget).toLocaleString("ru-RU")} ₸`
  );
}

$("#calculateButton")?.addEventListener("click", calculateEstimate);

function updateScale() {
  const scale = Number($("#scaleSelect")?.value);
  const real = Number($("#realSize")?.value);
  const drawing = Number($("#drawingSizeInput")?.value);

  if ($("#scaleResult")) {
    $("#scaleResult").textContent =
      scale > 0 && real >= 0
        ? (real / scale * 100).toFixed(2) + " см"
        : "—";
  }

  if ($("#realResult")) {
    $("#realResult").textContent =
      scale > 0 && drawing >= 0
        ? (drawing * scale / 100).toFixed(2) + " м"
        : "—";
  }
}

["scaleSelect", "realSize", "drawingSizeInput"].forEach(id => {
  $("#" + id)?.addEventListener("input", updateScale);
});

updateScale();
calculateEstimate();
renderHistory();

console.log("PLANWISE AI: JavaScript загружен успешно.");
