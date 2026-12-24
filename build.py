#!/usr/bin/env python3
"""Сборщик статического сайта wisepoint.kz.

Страницы лежат в src/pages/<lang>/*.html. Каждая начинается с блока
<!--META { ...json... } --> и дальше содержит HTML основной части.
Запуск:  python3 build.py            -> dist/ (для публикации на домене)
         python3 build.py --base /x  -> ссылки с префиксом /x (предпросмотр на GitHub Pages)
         python3 build.py --inline   -> dist-preview/ с самодостаточными HTML-файлами
"""
import datetime
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
CFG = json.loads((ROOT / "config.json").read_text("utf-8"))
SITE = CFG["site_url"].rstrip("/")
ARGS = sys.argv[1:]
BASE = ARGS[ARGS.index("--base") + 1].rstrip("/") if "--base" in ARGS else ""
INLINE = "--inline" in ARGS
PREVIEW = "--preview" in ARGS  # временный адрес: все страницы закрыты от индексации, без файла CNAME
OUT = ARGS[ARGS.index("--out") + 1] if "--out" in ARGS else ("dist-preview" if INLINE else "dist")
DIST = ROOT / OUT
TODAY = datetime.date.today().isoformat()

MONTHS_RU = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля",
             "августа", "сентября", "октября", "ноября", "декабря"]

STR = {
    "ru": {
        "skip": "Перейти к содержанию",
        "home_aria": "Wisepoint Advisory — на главную",
        "menu": "Открыть меню",
        "nav_aria": "Основная навигация",
        "lang_aria": "Выбор языка",
        "cta": "Финансовая диагностика",
        "footer_tagline": "Система финансового управления для растущего бизнеса.",
        "footer_services": "Услуги",
        "footer_company": "Компания",
        "dialog_close": "Закрыть",
        "dialog_title": "Заявка на финансовую диагностику",
        "dialog_text": "Оставьте контакты и, при желании, коротко опишите задачу. После отправки откроется WhatsApp с готовым сообщением.",
        "f_name": "Ваше имя", "f_company": "Компания", "f_phone": "Номер телефона",
        "f_message": "Кратко опишите задачу",
        "f_consent": "Согласен на обработку указанных персональных данных для связи по заявке.",
        "f_submit": "Отправить заявку в WhatsApp",
        "f_email": "или написать на info@wisepoint.kz",
        "topic_default": "Финансовая диагностика",
        "contact_eyebrow": "Первый разговор",
        "contact_h2": "Обсудим вашу задачу.",
        "contact_p": "На первой встрече определим, где находится проблема: в данных, методологии, процессах, команде или инструментах — и какой следующий шаг имеет смысл.",
        "contact_btn": "Заполнить короткую заявку",
        "contact_direct": "Связаться напрямую",
        "c_phone": "Телефон и WhatsApp", "c_email": "Email", "c_address": "Адрес",
        "faq_h2": "Вопросы и ответы",
        "author": "Автор",
        "author_name": "Бекет Нургалиев",
        "author_role": "управляющий партнер Wisepoint Advisory",
        "updated": "Обновлено",
        "related_h2": "Связанные страницы",
        "home_crumb": "Главная",
        "aside_btn": "Оставить заявку",
        "privacy_link": "Политика конфиденциальности",
        "cookie_settings": "Настройки cookie",
        "consent_aria": "Статистика посещений",
        "consent_text": "Сайт использует Яндекс Метрику и Google Analytics, чтобы мы понимали, как им пользуются посетители. Эти сервисы сохраняют файлы cookie и получают технические данные о посещении: IP-адрес, сведения об устройстве и браузере, просмотренные страницы. Данные передаются в Россию (ООО «Яндекс») и США (Google LLC). Статистику можно отключить.",
        "consent_more": "Подробнее — в Политике конфиденциальности",
        "consent_accept": "Понятно",
        "consent_decline": "Отключить статистику",
        "consent_enable": "Включить статистику",
    }
}

STR["kk"] = dict(STR["ru"], **{
    "privacy_link": "Құпиялылық саясаты",
    "cookie_settings": "Cookie баптаулары",
    "consent_aria": "Кіру статистикасы",
    "consent_text": "Сайт келушілердің оны қалай пайдаланатынын түсіну үшін Яндекс Метрика мен Google Analytics сервистерін қолданады. Бұл сервистер cookie файлдарын сақтайды және кіру туралы техникалық деректерді алады: IP-мекенжай, құрылғы мен браузер туралы мәліметтер, қаралған беттер. Деректер Ресейге («Яндекс» ЖШҚ) және АҚШ-қа (Google LLC) беріледі. Статистиканы өшіруге болады.",
    "consent_more": "Толығырақ — Құпиялылық саясатында",
    "consent_accept": "Түсінікті",
    "consent_decline": "Статистиканы өшіру",
    "consent_enable": "Статистиканы қосу",
    "skip": "Мазмұнға өту",
    "home_aria": "Wisepoint Advisory — басты бет",
    "menu": "Мәзірді ашу",
    "nav_aria": "Негізгі навигация",
    "lang_aria": "Тілді таңдау",
    "cta": "Қаржылық диагностика",
    "footer_tagline": "Өсіп келе жатқан бизнеске арналған қаржылық басқару жүйесі.",
    "footer_services": "Қызметтер",
    "footer_company": "Компания",
    "dialog_close": "Жабу",
    "dialog_title": "Қаржылық диагностикаға өтінім",
    "dialog_text": "Байланыс деректеріңізді қалдырыңыз және қаласаңыз, міндетіңізді қысқаша сипаттаңыз. Жібергеннен кейін дайын хабарламасы бар WhatsApp ашылады.",
    "f_name": "Атыңыз", "f_company": "Компания", "f_phone": "Телефон нөмірі",
    "f_message": "Міндетті қысқаша сипаттаңыз",
    "f_consent": "Өтінім бойынша байланысу үшін көрсетілген дербес деректерді өңдеуге келісемін.",
    "f_submit": "Өтінімді WhatsApp арқылы жіберу",
    "f_email": "немесе info@wisepoint.kz поштасына жазу",
    "topic_default": "Қаржылық диагностика",
    "home_crumb": "Басты бет",
    "address": "Алматы қ., Кенесары хан көшесі, 83/6, 7-кеңсе",
    "legal": "Wisepoint Advisory ИП",
    "org_desc": "Алматыдағы консалтингтік компания: Қазақстандағы өсіп келе жатқан және халықаралық компанияларға арналған басқарушылық есеп, бюджеттеу, қаржылық модельдеу және аутсорсингтегі қаржы директоры.",
})

STR["en"] = dict(STR["ru"], **{
    "privacy_link": "Privacy policy",
    "cookie_settings": "Cookie settings",
    "consent_aria": "Visit statistics",
    "consent_text": "This site uses Yandex Metrica and Google Analytics so we can understand how visitors use it. These services set cookies and receive technical data about your visit: IP address, device and browser details, pages viewed. The data is transferred to Russia (Yandex LLC) and the United States (Google LLC). You can turn the statistics off.",
    "consent_more": "Details in the Privacy policy",
    "consent_accept": "OK",
    "consent_decline": "Turn off statistics",
    "consent_enable": "Turn statistics on",
    "skip": "Skip to content",
    "home_aria": "Wisepoint Advisory — home",
    "menu": "Open menu",
    "nav_aria": "Primary navigation",
    "lang_aria": "Language",
    "cta": "Discuss your needs",
    "footer_tagline": "Finance reporting and advisory support for businesses in Kazakhstan.",
    "footer_services": "Services",
    "footer_company": "Company",
    "dialog_close": "Close",
    "dialog_title": "Tell us about your finance requirements",
    "dialog_text": "Leave your contact details and a short description of your requirements. WhatsApp will open with a prepared message.",
    "f_name": "Your name", "f_company": "Company", "f_phone": "Phone number",
    "f_message": "Briefly describe your requirements",
    "f_consent": "I agree to the processing of the provided personal data for the purpose of responding to this enquiry.",
    "f_submit": "Send enquiry via WhatsApp",
    "f_email": "or email info@wisepoint.kz",
    "topic_default": "Finance requirements discussion",
    "home_crumb": "Home",
    "address": "83/6 Kenesary Khan St., Office 7, Almaty, Kazakhstan",
    "legal": "Wisepoint Advisory, individual entrepreneur",
    "org_desc": "Almaty-based advisory firm: management reporting, budgeting, financial modelling and outsourced CFO services for growing and international companies in Kazakhstan.",
})

STR["zh"] = dict(STR["ru"], **{
    "privacy_link": "隐私政策",
    "cookie_settings": "Cookie 设置",
    "consent_aria": "访问统计",
    "consent_text": "本网站使用 Yandex Metrica 和 Google Analytics，以便我们了解访问者如何使用网站。这些服务会保存 Cookie，并获取有关访问的技术数据：IP 地址、设备和浏览器信息、浏览的页面。数据将传输至俄罗斯（Yandex LLC）和美国（Google LLC）。您可以关闭统计。",
    "consent_more": "详情请见隐私政策（英文）",
    "consent_accept": "知道了",
    "consent_decline": "关闭统计",
    "consent_enable": "开启统计",
    "skip": "跳至主要内容",
    "home_aria": "Wisepoint Advisory — 首页",
    "menu": "打开菜单",
    "nav_aria": "主导航",
    "lang_aria": "语言",
    "cta": "咨询需求",
    "footer_tagline": "为在哈萨克斯坦运营的企业提供财务报告与咨询支持。",
    "footer_services": "服务",
    "footer_company": "公司",
    "dialog_close": "关闭",
    "dialog_title": "告诉我们您的财务需求",
    "dialog_text": "请留下您的联系方式并简要说明需求。提交后将打开 WhatsApp 并生成预填消息。",
    "f_name": "您的姓名", "f_company": "公司", "f_phone": "电话号码",
    "f_message": "请简要说明您的需求",
    "f_consent": "我同意为回复本次咨询之目的处理所提供的个人信息。",
    "f_submit": "通过 WhatsApp 发送咨询",
    "f_email": "或发送邮件至 info@wisepoint.kz",
    "topic_default": "财务需求沟通",
    "home_crumb": "首页",
    "address": "哈萨克斯坦阿拉木图市Kenesary Khan街83/6号，7号办公室",
    "legal": "Wisepoint Advisory（个体企业家）",
    "org_desc": "位于阿拉木图的咨询公司：为在哈萨克斯坦的成长型企业和国际企业提供管理报告、预算、财务建模和外包财务总监服务。",
})


def esc(text):
    return html.escape(str(text), quote=True)


def strip_tags(text):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text))).strip()


def typo(text):
    """Неразрывные пробелы в числах, перед знаком процента, тенге и тире."""
    text = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", text)
    text = text.replace(" ₸", "\u00a0₸").replace(" %", "\u00a0%").replace(" — ", "\u00a0— ")
    return text


def human_date(iso, lang="ru"):
    y, m, d = (int(x) for x in iso.split("-"))
    if lang == "ru":
        return f"{d} {MONTHS_RU[m - 1]} {y}"
    return iso


def url(path):
    """Внутренняя ссылка с учетом префикса предпросмотра."""
    return f"{BASE}{path}"


def absolute(path):
    return f"{SITE}{path}"


def load_pages():
    pages = []
    for file in sorted((SRC / "pages").rglob("*.html")):
        raw = file.read_text("utf-8")
        match = re.match(r"\s*<!--META\s*(\{.*?\})\s*-->", raw, re.S)
        if not match:
            raise SystemExit(f"Нет блока META: {file}")
        meta = json.loads(match.group(1))
        meta["_body"] = raw[match.end():].strip()
        meta["_file"] = str(file.relative_to(ROOT))
        meta.setdefault("lang", file.parent.name)
        meta.setdefault("template", "inner")
        meta.setdefault("updated", CFG.get("default_updated", TODAY))
        pages.append(meta)
    return pages


# ---------- JSON-LD ----------

def org_node(lang="ru"):
    return {
        "@type": "ProfessionalService",
        "@id": f"{SITE}/#organization",
        "name": CFG["brand"],
        "legalName": CFG["legal_name"],
        "url": f"{SITE}/",
        "logo": absolute("/assets/wisepoint-mark.svg"),
        "image": absolute(CFG["og_image"]),
        "description": STR[lang].get("org_desc", "Консалтинговая компания из Алматы: управленческий учет, бюджетирование, финансовое моделирование и финансовый директор на аутсорсе для растущих и международных компаний в Казахстане."),
        "foundingDate": CFG["founding_year"],
        "telephone": CFG["phone_e164"],
        "email": CFG["email"],
        "priceRange": "от 450 000 ₸",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": CFG["address_street"],
            "addressLocality": CFG["address_city"],
            "addressCountry": CFG["address_country"],
        },
        "areaServed": {"@type": "Country", "name": "Казахстан"},
        "founder": {"@id": f"{SITE}/o-kompanii/#beket-nurgaliyev"},
        "sameAs": CFG["same_as"],
    }


def person_node():
    return {
        "@type": "Person",
        "@id": f"{SITE}/o-kompanii/#beket-nurgaliyev",
        "name": "Бекет Нургалиев",
        "alternateName": "Beket Nurgaliyev",
        "jobTitle": "Управляющий партнер",
        "worksFor": {"@id": f"{SITE}/#organization"},
        "image": absolute("/assets/beket-nurgaliyev.jpg"),
        "url": absolute("/o-kompanii/"),
        "knowsAbout": ["Корпоративные финансы", "Управленческий учет", "FP&A",
                       "Бюджетирование", "Финансовое моделирование", "Due diligence", "1С и BI"],
    }


def jsonld(page):
    graph = [org_node(page["lang"])]
    path = page["path"]
    page_url = absolute(path)
    schema = page.get("schema", {})
    kind = schema.get("type", "WebPage")

    if page.get("template") == "home":
        graph.append({"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/",
                      "name": CFG["brand"], "inLanguage": page["lang"],
                      "publisher": {"@id": f"{SITE}/#organization"}})
    if kind == "AboutPage" or page.get("template") == "home":
        graph.append(person_node())

    web_page = {"@type": "AboutPage" if kind == "AboutPage" else ("ContactPage" if kind == "ContactPage" else "WebPage"),
                "@id": f"{page_url}#webpage", "url": page_url, "name": page["title"],
                "description": page["description"], "inLanguage": page["lang"],
                "isPartOf": {"@id": f"{SITE}/#website"},
                "about": {"@id": f"{SITE}/#organization"},
                "dateModified": page["updated"]}
    graph.append(web_page)

    if kind == "Service":
        service = {"@type": "Service", "@id": f"{page_url}#service",
                   "name": schema.get("name", page.get("h1", page["title"])),
                   "serviceType": schema.get("serviceType", schema.get("name", "")),
                   "description": page["description"], "url": page_url,
                   "provider": {"@id": f"{SITE}/#organization"},
                   "areaServed": {"@type": "Country", "name": "Казахстан"}}
        if schema.get("offers"):
            service["offers"] = [{"@type": "Offer", "name": o["name"], "price": o["price"],
                                  "priceCurrency": "KZT", "url": page_url} for o in schema["offers"]]
        graph.append(service)

    if kind == "Article":
        graph.append(person_node())
        graph.append({"@type": "BlogPosting", "@id": f"{page_url}#article",
                      "headline": strip_tags(page.get("h1", page["title"])),
                      "description": page["description"],
                      "datePublished": page.get("published", page["updated"]),
                      "dateModified": page["updated"],
                      "inLanguage": page["lang"],
                      "image": absolute(CFG["og_image"]),
                      "author": {"@id": f"{SITE}/o-kompanii/#beket-nurgaliyev"},
                      "publisher": {"@id": f"{SITE}/#organization"},
                      "mainEntityOfPage": {"@id": f"{page_url}#webpage"}})

    crumbs = page.get("breadcrumbs")
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": STR[page["lang"]]["home_crumb"], "item": absolute(CFG["lang_home"][page["lang"]])}]
        for i, (name, cpath) in enumerate(crumbs, start=2):
            items.append({"@type": "ListItem", "position": i, "name": name, "item": absolute(cpath)})
        graph.append({"@type": "BreadcrumbList", "@id": f"{page_url}#breadcrumbs", "itemListElement": items})

    faq = page.get("faq")
    if faq:
        graph.append({"@type": "FAQPage", "@id": f"{page_url}#faq", "mainEntity": [
            {"@type": "Question", "name": strip_tags(q),
             "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faq]})

    data = {"@context": "https://schema.org", "@graph": graph}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


# ---------- Общие части ----------

def asset_version(name):
    """Короткий отпечаток файла: после обновления браузеры не берут старую копию из кеша."""
    import hashlib
    return hashlib.sha1((SRC / "static" / name).read_bytes()).hexdigest()[:8]


def analytics_ids():
    """Идентификаторы счетчиков для app.js; пусто, если аналитика выключена."""
    a = CFG.get("analytics", {})
    if not a.get("enabled"):
        return {}
    ids = {}
    if a.get("google_tag_id"):
        ids["gtag"] = a["google_tag_id"]
    if a.get("metrika_id"):
        ids["metrika"] = int(a["metrika_id"])
    return ids


PRIVACY_PATH = "/politika-konfidencialnosti/"
HAS_PRIVACY = (SRC / "pages" / "ru" / "politika-konfidencialnosti.html").exists()
# Переводы политики: (файл-источник, адрес). Китайская версия сайта ссылается на английский текст.
PRIVACY_TRANSLATIONS = {
    "kk": ("kk/qupiyalylyq-sayasaty.html", "/kk/qupiyalylyq-sayasaty/"),
    "en": ("en/privacy-policy.html", "/en/privacy-policy/"),
    "zh": ("en/privacy-policy.html", "/en/privacy-policy/"),
}


def privacy_path(lang):
    """Адрес политики на языке страницы; если перевода нет — русский текст."""
    source, path = PRIVACY_TRANSLATIONS.get(lang, ("", PRIVACY_PATH))
    if source and (SRC / "pages" / source).exists():
        return path
    return PRIVACY_PATH


def head(page):
    lang = page["lang"]
    path = page["path"]
    a = CFG["analytics"]
    html_lang = {"zh": "zh-CN"}.get(lang, lang)
    parts = [
        "<!doctype html>",
        f'<html lang="{html_lang}">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(page['title'])}</title>",
        f'<meta name="description" content="{esc(page["description"])}">',
        '<meta name="theme-color" content="#0a2427">',
    ]
    if page.get("noindex") or PREVIEW:
        parts.append('<meta name="robots" content="noindex, follow">')
    else:
        parts.append(f'<link rel="canonical" href="{absolute(path)}">')
    alternates = page.get("alternates")
    if alternates:
        for code, apath in alternates.items():
            hreflang = {"zh": "zh-CN"}.get(code, code)
            parts.append(f'<link rel="alternate" hreflang="{hreflang}" href="{absolute(apath)}">')
        default = alternates.get("ru", path)
        parts.append(f'<link rel="alternate" hreflang="x-default" href="{absolute(default)}">')
    if a.get("google_site_verification"):
        parts.append(f'<meta name="google-site-verification" content="{esc(a["google_site_verification"])}">')
    if a.get("yandex_verification"):
        parts.append(f'<meta name="yandex-verification" content="{esc(a["yandex_verification"])}">')
    if a.get("bing_verification"):
        parts.append(f'<meta name="msvalidate.01" content="{esc(a["bing_verification"])}">')
    og_type = "article" if page.get("schema", {}).get("type") == "Article" else "website"
    parts += [
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:site_name" content="{esc(CFG["brand"])}">',
        f'<meta property="og:locale" content="{ {"ru": "ru_RU", "kk": "kk_KZ", "en": "en_US", "zh": "zh_CN"}.get(lang, "ru_RU") }">',
        f'<meta property="og:title" content="{esc(page.get("og_title", page["title"]))}">',
        f'<meta property="og:description" content="{esc(page["description"])}">',
        f'<meta property="og:url" content="{absolute(path)}">',
        f'<meta property="og:image" content="{absolute(CFG["og_image"])}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<link rel="icon" href="{url("/assets/wisepoint-mark.svg")}" type="image/svg+xml">',
    ]
    if INLINE:
        css = (SRC / "static" / "styles.css").read_text("utf-8")
        parts.append(f"<style>{css}</style>")
    else:
        parts.append(f'<link rel="stylesheet" href="{url("/styles.css")}?v={asset_version("styles.css")}">')
    parts.append("<noscript><style>.reveal{opacity:1;transform:none}</style></noscript>")
    parts.append(jsonld(page))
    ids = analytics_ids()
    if ids:
        # Сами счетчики загружает app.js, если посетитель не отключил статистику.
        parts.append("<script>window.WP_ANALYTICS=" + json.dumps(ids) + ";</script>")
    parts.append("</head>")
    return "\n".join(parts)


def asset(name):
    """Путь к картинке; в режиме предпросмотра SVG встраиваются в страницу."""
    if INLINE and name.endswith(".svg"):
        import base64
        data = (SRC / "static" / "assets" / name).read_bytes()
        return "data:image/svg+xml;base64," + base64.b64encode(data).decode()
    return url(f"/assets/{name}")


def header(page):
    lang = page["lang"]
    s = STR[lang]
    nav = "\n".join(f'        <a href="{url(p)}">{esc(n)}</a>' for n, p in CFG["nav"][lang])
    alternates = page.get("alternates", {})
    switch = []
    for code, label in (("ru", "RU"), ("kk", "KZ"), ("en", "EN"), ("zh", "中文")):
        target = alternates.get(code, CFG["lang_home"][code])
        hl = {"zh": "zh-CN"}.get(code, code)
        active = ' class="active" aria-current="page"' if code == lang else ""
        switch.append(f'        <a{active} href="{url(target)}" lang="{hl}">{label}</a>')
    home = url(CFG["lang_home"][lang])
    return f"""<body class="lang-{lang}">
  <a class="skip-link" href="#main">{s['skip']}</a>

  <header class="site-header" id="top">
    <div class="shell nav-shell">
      <a class="wordmark" href="{home}" aria-label="{s['home_aria']}">
        <img src="{asset('wisepoint-logo.svg')}" alt="Wisepoint Advisory" width="205" height="44">
      </a>

      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">
        <span></span><span></span><span></span>
        <span class="sr-only">{s['menu']}</span>
      </button>

      <nav class="main-nav" id="main-nav" aria-label="{s['nav_aria']}">
{nav}
      </nav>

      <div class="language-switch" role="group" aria-label="{s['lang_aria']}">
{chr(10).join(switch)}
      </div>

      <a class="nav-cta" href="#contact" data-topic="{esc(page.get('cta_topic', s['topic_default']))}">{s['cta']} <span>↗</span></a>
    </div>
  </header>
"""


def contact_section(page):
    lang = page["lang"]
    s = STR[lang]
    topic = esc(page.get("cta_topic", s["topic_default"]))
    h2 = esc(page.get("contact_h2", s["contact_h2"]))
    return f"""
    <section class="contact" id="contact">
      <div class="shell contact-grid">
        <div class="contact-copy">
          <p class="eyebrow"><span></span> {s['contact_eyebrow']}</p>
          <h2>{h2}</h2>
          <p>{s['contact_p']}</p>
        </div>
        <div class="contact-panel">
          <button class="diagnostic-launch" type="button" data-topic="{topic}" data-dialog-title="{esc(page.get('dialog_title', s['dialog_title']))}"><span>01</span> {s['contact_btn']} <b>↗</b></button>
          <div class="contact-direct">
            <p>{s['contact_direct']}</p>
            <a href="tel:{CFG['phone_e164']}"><span>{s['c_phone']}</span><strong>{CFG['phone_display']}</strong></a>
            <a href="mailto:{CFG['email']}"><span>{s['c_email']}</span><strong>{CFG['email']}</strong></a>
            <a href="{CFG['maps_url']}" target="_blank" rel="noopener"><span>{s['c_address']}</span><strong>{CFG['address_display']}</strong></a>
          </div>
        </div>
      </div>
    </section>"""


def footer(page):
    lang = page["lang"]
    s = STR[lang]
    services = "".join(f'<a href="{url(p)}">{esc(n)}</a>' for n, p in CFG["footer_services"][lang])
    company = "".join(f'<a href="{url(p)}">{esc(n)}</a>' for n, p in CFG["footer_company"][lang])
    social = ('<a href="https://www.instagram.com/wisepoint.kz/" target="_blank" rel="noopener">Instagram</a>'
              '<a href="https://www.linkedin.com/company/wisepoint-advisory/" target="_blank" rel="noopener">LinkedIn</a>')
    if INLINE:
        script = "<script>" + (SRC / "static" / "app.js").read_text("utf-8") + "</script>"
    else:
        script = f'<script src="{url("/app.js")}?v={asset_version("app.js")}"></script>'
    privacy_url = url(privacy_path(lang))
    legal_links = ""
    banner = ""
    consent_label = s['f_consent']
    if HAS_PRIVACY:
        legal_links = f'<a href="{privacy_url}">{s["privacy_link"]}</a>'
        consent_label += f' <a href="{privacy_url}" target="_blank" rel="noopener">{s["privacy_link"]}</a>'
    if analytics_ids() and HAS_PRIVACY:
        legal_links += f'<button class="link-button" type="button" data-consent-open>{s["cookie_settings"]}</button>'
        banner = f"""
  <div class="consent-banner" id="consent-banner" role="region" aria-label="{s['consent_aria']}" hidden>
    <p>{s['consent_text']} <a href="{privacy_url}">{s['consent_more']}</a>.</p>
    <div class="consent-actions">
      <button class="button button-primary" type="button" data-consent="ack">{s['consent_accept']}</button>
      <button class="button button-ghost" type="button" data-consent="denied">{s['consent_decline']}</button>
      <button class="button button-ghost" type="button" data-consent="granted" hidden>{s['consent_enable']}</button>
    </div>
  </div>
"""
    return f"""
  <footer class="site-footer">
    <div class="shell footer-grid">
      <div>
        <a class="wordmark footer-wordmark" href="{url(CFG['lang_home'][lang])}"><img src="{asset('wisepoint-logo-light.svg')}" alt="Wisepoint Advisory" width="205" height="44" loading="lazy"></a>
        <p>{s['footer_tagline']}</p>
      </div>
      <div class="footer-links"><b>{s['footer_services']}</b>{services}</div>
      <div class="footer-links"><b>{s['footer_company']}</b>{company}{social}</div>
      <div class="footer-meta"><a href="tel:{CFG['phone_e164']}">{CFG['phone_display']}</a><a href="mailto:{CFG['email']}">{CFG['email']}</a><span>{s.get('address', CFG['address_display'])}</span><span>© <span id="year"></span> {s.get('legal', CFG['legal_name'])}</span>{legal_links}</div>
    </div>
  </footer>

  <dialog class="contact-dialog" id="contact-dialog" aria-labelledby="dialog-title">
    <button class="dialog-close" type="button" aria-label="{s['dialog_close']}">×</button>
    <p class="section-index">Wisepoint Advisory</p>
    <h2 id="dialog-title">{s['dialog_title']}</h2>
    <p>{s['dialog_text']}</p>
    <form class="diagnostic-form" id="diagnostic-form">
      <input type="hidden" id="request-topic" value="{s['topic_default']}">
      <label>{s['f_name']}<span>*</span><input id="client-name" name="name" type="text" autocomplete="name" required></label>
      <label>{s['f_company']}<span>*</span><input id="client-company" name="company" type="text" autocomplete="organization" required></label>
      <label>{s['f_phone']}<span>*</span><input id="client-phone" name="phone" type="tel" autocomplete="tel" placeholder="+7 ___ ___ __ __" required></label>
      <label>{s['f_message']}<textarea id="client-message" name="message" rows="3"></textarea></label>
      <label class="consent"><input type="checkbox" required><span>{consent_label}</span></label>
      <button class="button button-primary" type="submit">{s['f_submit']}</button>
      <a class="form-email" href="mailto:{CFG['email']}">{s['f_email']}</a>
    </form>
  </dialog>
{banner}
  {script}
</body>
</html>
"""


# ---------- Шаблон внутренней страницы ----------

def inner_main(page):
    lang = page["lang"]
    s = STR[lang]
    page = dict(page)
    page["lead"] = fix_links(page["lead"])
    if page.get("facts"):
        page["facts"] = [[k, fix_links(v)] for k, v in page["facts"]]
    if page.get("faq"):
        page["faq"] = [[q, fix_links(a)] for q, a in page["faq"]]
    if page.get("aside"):
        card = dict(page["aside"])
        card["rows"] = [[k, fix_links(v)] for k, v in card.get("rows", [])]
        if card.get("note"):
            card["note"] = fix_links(card["note"])
        page["aside"] = card
    crumbs = [f'<li><a href="{url(CFG["lang_home"][lang])}">{s["home_crumb"]}</a></li>']
    trail = page.get("breadcrumbs", [])
    for i, (name, cpath) in enumerate(trail):
        if i == len(trail) - 1:
            crumbs.append(f'<li aria-current="page">{esc(name)}</li>')
        else:
            crumbs.append(f'<li><a href="{url(cpath)}">{esc(name)}</a></li>')
    facts = ""
    if page.get("facts"):
        facts = '<div class="facts">' + "".join(
            f"<div><span>{esc(k)}</span><strong>{v}</strong></div>" for k, v in page["facts"]) + "</div>"
    faq_html = ""
    if page.get("faq"):
        items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in page["faq"])
        faq_html = f'\n<h2 id="faq">{s["faq_h2"]}</h2>\n<div class="faq">{items}</div>'
    author = ""
    if page.get("author", True):
        author = (f'\n<p class="author-line">{s["author"]}: <a href="{url("/o-kompanii/")}">{s["author_name"]}</a>, '
                  f'{s["author_role"]} · {s["updated"]}: <time datetime="{page["updated"]}">{human_date(page["updated"], lang)}</time></p>')
    aside = ""
    grid_class = "shell page-grid single"
    card = page.get("aside")
    if card:
        grid_class = "shell page-grid"
        rows = "".join(f"<dt>{esc(k)}</dt><dd>{v}</dd>" for k, v in card.get("rows", []))
        note = f'<small>{card["note"]}</small>' if card.get("note") else ""
        aside = (f'\n        <aside><div class="aside-card"><h2>{esc(card["title"])}</h2><dl>{rows}</dl>'
                 f'<button class="button" type="button" data-topic="{esc(page.get("cta_topic", s["topic_default"]))}" '
                 f'data-dialog-title="{esc(page.get("dialog_title", s["dialog_title"]))}">{esc(card.get("button", s["aside_btn"]))}</button>{note}</div></aside>')
    related = ""
    if page.get("related"):
        cards = "".join(f'<a href="{url(p)}"><span>{esc(tag)}</span><strong>{esc(name)}</strong><em>{esc(text)}</em></a>'
                        for tag, name, text, p in page["related"])
        related = f'\n    <section class="related-band"><div class="shell"><h2>{s["related_h2"]}</h2><div class="related">{cards}</div></div></section>'
    return f"""
  <main id="main">
    <section class="page-hero">
      <div class="shell">
        <ol class="breadcrumbs">{''.join(crumbs)}</ol>
        <p class="eyebrow"><span></span> {esc(page.get('eyebrow', ''))}</p>
        <h1>{page['h1']}</h1>
        <p class="page-lead">{page['lead']}</p>
        {facts}
      </div>
    </section>

    <section class="page-body">
      <div class="{grid_class}">
        <article class="prose">
{page['_body']}{faq_html}{author}
        </article>{aside}
      </div>
    </section>{related}
{contact_section(page) if page.get("contact", True) else ""}
  </main>
"""


def fix_links(text):
    """Добавляет префикс предпросмотра к внутренним ссылкам в теле страницы."""
    if not BASE:
        return text
    return re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}/', text)


def render(page):
    if page["template"] == "home":
        main = "\n  <main id=\"main\">\n" + fix_links(page["_body"]) + "\n  </main>\n"
    elif page["template"] == "raw":
        main = "\n  <main id=\"main\">\n" + fix_links(page["_body"]) + "\n" + contact_section(page) + "\n  </main>\n"
    else:
        page = dict(page, _body=fix_links(page["_body"]))
        main = inner_main(page)
    out = head(page) + "\n" + header(page) + typo(main) + footer(page)
    if INLINE:
        import base64
        photo = SRC / "static" / "assets" / "beket-nurgaliyev.jpg"
        uri = "data:image/jpeg;base64," + base64.b64encode(photo.read_bytes()).decode()
        out = out.replace('src="/assets/beket-nurgaliyev.jpg"', f'src="{uri}"')
    return out


def write_sitemap(pages):
    rows = []
    for page in pages:
        if page.get("noindex"):
            continue
        links = ""
        for code, apath in (page.get("alternates") or {}).items():
            hreflang = {"zh": "zh-CN"}.get(code, code)
            links += f'\n    <xhtml:link rel="alternate" hreflang="{hreflang}" href="{absolute(apath)}"/>'
        rows.append(f"  <url>\n    <loc>{absolute(page['path'])}</loc>\n    <lastmod>{page['updated']}</lastmod>{links}\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    (DIST / "sitemap.xml").write_text(xml, "utf-8")


ROBOTS = f"""# wisepoint.kz — сайт открыт для поисковых систем и ИИ-ассистентов
User-agent: *
Allow: /

# Поисковые роботы ИИ-сервисов (перечислены явно, чтобы разрешение было однозначным)
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
"""


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    pages = load_pages()
    for page in pages:
        target = DIST / page["path"].lstrip("/")
        if page["path"].endswith("/"):
            target = target / "index.html"
        if INLINE:
            name = page["path"].strip("/").replace("/", "__") or "index"
            target = DIST / f"{name}.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(page), "utf-8")
    if not INLINE:
        shutil.copytree(SRC / "static", DIST, dirs_exist_ok=True)
        write_sitemap(pages)
        (DIST / "robots.txt").write_text(ROBOTS, "utf-8")
        if PREVIEW and (DIST / "CNAME").exists():
            (DIST / "CNAME").unlink()
    print(f"Собрано страниц: {len(pages)} -> {DIST.name}/  (base='{BASE}', inline={INLINE})")


if __name__ == "__main__":
    main()
