#!/usr/bin/env python3
"""Тексты казахской, английской и китайской главных страниц.

Перенесены с действующего сайта wisepoint.kz (декабрь 2026). Порядок строк совпадает
с выводом `python3 tools/i18n.py dump`; N оставляет строку русского шаблона без изменений.
Запуск: python3 tools/i18n_data.py  -> tools/i18n/<lang>.json и src/pages/<lang>/index.html
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
N = None
ALT = {"ru": "/", "kk": "/kk/", "en": "/en/", "zh": "/zh/"}


def seg(size, *items):
    assert len(items) == size, f"ожидалось {size}, получено {len(items)}: {items[:2]}"
    return list(items)


# ---------------------------------------------------------------- English
EN = (
    seg(8, "Management reporting and finance support in Kazakhstan", "Finance in Kazakhstan.",
        "Clear to management and headquarters.",
        "English-language management reporting, financial controlling and FP&amp;A for international and foreign-owned businesses operating in Kazakhstan. We turn local accounting data into reliable reports, forecasts and decisions.",
        "Discuss your reporting needs", "Explore services", N,
        "From local 1C and banking data to a consistent monthly reporting and forecasting cycle.")
    + seg(22, "Flow from local finance data to management reporting", "Management-ready finance view", "Current",
          "1C / ERP", "Banks", N, N,
          "Reporting logic", "Local data → management insight", "consistent definitions · controls · ownership",
          N, N, "Performance", N, N, "Liquidity", N, N, "Capital",
          "Reporting pack", "Forecast", "Management actions")
    + seg(8, "20+ years", "in corporate finance", "Monthly reporting", "prepared in English",
          "1C · Excel · BI", "data and automation", "Local execution", "international communication")
    + seg(22, "01 / When we help", "Local numbers. Management-grade answers.",
          "International businesses rarely need another spreadsheet. They need timely, consistent finance information that local management and headquarters can both rely on.",
          N, "Are monthly reports late or difficult to reconcile?", "",
          "We establish a reliable close and reporting calendar, clear ownership and one consistent reporting pack.",
          N, "Does statutory accounting fail to explain business performance?",
          "We translate local accounting data into management P&amp;L, cash flow, balance sheet and operational drivers.",
          N, "Can management trust the budget and forecast?",
          "We build driver-based plans, rolling forecasts and variance analysis linked to business decisions.",
          N, "Is liquidity visible early enough?",
          "We introduce cash forecasting, payment planning and controls over short- and medium-term funding needs.",
          N, "Are you preparing for an investment, acquisition or financing?",
          "We analyse financial performance, data quality, risks and value drivers for decision-makers.",
          N, "Does the local finance team need senior support in English?",
          "We bridge local data and processes with the expectations of shareholders, management and headquarters.")
    + seg(3, "02 / Services", "Reliable finance information — delivered as a repeatable management process.",
          "Engagements can start with a focused review, an implementation project or ongoing monthly support. Scope is built around your reporting requirements, local systems and decision cycle.")
    + seg(14, N, "Core service", "Management reporting &amp; automation",
          "We design and run an English-language monthly reporting pack based on local accounting and operational data, with clear definitions, controls and delivery deadlines.",
          "Outcome", "P&amp;L, cash flow, balance sheet and management dashboards that reconcile", "Scope", N,
          "reporting requirements and close calendar;", "mapping from 1C or ERP to management reporting;",
          "P&amp;L, cash flow and balance sheet;", "management dashboards and commentary;",
          "data validation and reconciliations;", "automation using Excel, BI and specialised platforms.")
    + seg(12, N, "Financial controlling &amp; FP&amp;A",
          "We connect budgets, forecasts and actual results so management can understand variances, challenge assumptions and act early.",
          "Outcome", "A disciplined planning, forecasting and performance review cycle", "Scope", N,
          "annual budget and rolling forecast;", "driver-based planning;", "budget versus actual analysis;",
          "scenario and sensitivity analysis;",
          "management commentary;</li><li>support for monthly performance reviews.")
    + seg(12, N, "Cash &amp; liquidity management",
          "We provide forward-looking visibility over cash needs and introduce practical controls for payments, working capital and funding decisions.",
          "Outcome", "Cash forecast, payment calendar and controlled liquidity", "Scope", N,
          "short- and medium-term cash forecast;", "payment calendar and approval rules;", "working capital analysis;",
          "receivables, payables and inventory drivers;",
          "liquidity scenarios;</li><li>funding requirement visibility.")
    + seg(12, N, "Financial due diligence",
          "We assess the quality of earnings, cash flows, working capital and financial information for acquisitions, investments, financing or shareholder review.",
          "Outcome", "A clear view of financial risks, adjustments and decision-critical findings", "Scope", N,
          "quality of earnings analysis;", "historical financial review;", "net debt and working capital;",
          "data quality and accounting issues;",
          "risk and red-flag analysis;</li><li>management-ready findings in English.")
    + seg(13, N, "Financial modelling &amp; business valuation support",
          "We build integrated financial models and decision-grade valuation analyses. Where a formal valuation report is required, we coordinate with an independent licensed valuation firm.",
          "Outcome", "Transparent assumptions, scenarios, capital needs and valuation range", "Scope", N,
          "integrated operating and financial model;", "P&amp;L, cash flow and balance sheet forecast;",
          "scenario and sensitivity analysis;", "DCF and market-based valuation analysis;",
          "materials for investors, lenders or shareholders;",
          "coordination with licensed valuation partners when required.")
    + seg(19, "03 / Approach", "Start with reporting requirements. Then align data, controls and technology.",
          "Automation is valuable only when definitions, ownership and reconciliations are clear. Our work follows four practical stages.",
          N, "Assess", "Define the decisions and reporting requirements",
          "We clarify stakeholder expectations, reporting deadlines, local systems, data owners and current pain points.",
          N, "Design", "Build the reporting and control framework",
          "We define reporting formats, mappings, policies, planning logic, responsibilities and review procedures.",
          N, "Implement", "Connect, validate and automate the data",
          "We configure tools, reconcile outputs, resolve data gaps and complete the first reporting cycle.",
          N, "Operate", "Run a consistent monthly finance cycle",
          "We support reporting, forecasting, management review and follow-through on agreed actions.")
    + seg(13, "Selected case", "Trading + manufacturing",
          "A growing group had several 1C databases but no reliable view of profitability and cash.",
          "The business combined wholesale, retail and manufacturing operations. Management needed one financial model across entities and business lines.",
          "What the integrated model revealed",
          "Reconstructed three years of net profit", "using one consistent management reporting logic.",
          "Separated business-line economics", "and identified a loss-making manufacturing unit.",
          "Explained the cash conversion issue", "accumulated profit had been absorbed by inventory growth.",
          "Management outcome",
          "The owners received a reconciled explanation of performance and cash — not another disconnected spreadsheet.")
    + seg(12, "04 / Technology", "Technology should support the finance process — not define it.",
          "We work with the client's existing systems and recommend the simplest reliable architecture for the required reporting outcome.",
          "Technology reduces manual work and spreadsheet dependency, while professional responsibility for definitions, controls and conclusions remains with the finance adviser.",
          "Sources", "1C · ERP · banks · CRM · Excel", "Control layer", "Mappings · reconciliations · data validation",
          "Delivery", "Excel · BI · specialised platforms", "Output", "Reports · forecasts · commentary · actions")
    + seg(14, "Beket Nurgaliyev, Managing Partner at Wisepoint Advisory", "Managing Partner", "Beket Nurgaliyev",
          "Finance executive and adviser", "05 / About",
          "Senior corporate finance expertise with local execution in Kazakhstan.",
          "Beket Nurgaliyev, Managing Partner of Wisepoint Advisory, has more than 20 years of corporate finance experience. He has served as CFO in manufacturing, agribusiness and trading companies, worked at Toyota Tsusho, led financial reporting and budgeting at BI Group, and supported transactions at Deloitte and PwC.",
          "He now helps management teams build reliable reporting, planning and financial control processes in Kazakhstan. Beket holds an MBA in Finance.",
          "Corporate finance", "Management reporting", "FP&amp;A", "Due diligence", "1C and BI", "Financial modelling")
    + seg(12, N, "Financial clarity", "We make definitions, assumptions, reconciliations and limitations explicit.",
          N, "Decision usefulness", "Reports are designed around management decisions, not the number of files delivered.",
          N, "Reliable process", "Clear ownership, controls and deadlines make reporting repeatable.",
          N, "Professional independence", "Client interests and sound finance methodology guide our recommendations.")
    + seg(16, "06 / Local finance partner",
          "A practical bridge between Kazakhstan operations and international stakeholders.",
          "For international management", "Local finance information in a format headquarters can use",
          "English-language reporting, commentary and finance support aligned with local systems and business realities.",
          "Reporting for headquarters", "Tell us about your finance requirements", "Discuss your requirements", N,
          "For local finance teams", "Senior support that strengthens the existing function",
          "Reporting design, FP&amp;A, controls and automation delivered with your accountants, finance team and external advisers.",
          "Support for the local finance team", "Tell us about your finance requirements", "Discuss a working model", N)
    + seg(14, "Initial discussion", "Tell us about your finance requirements in Kazakhstan.",
          "In the first conversation we will clarify stakeholders, reporting needs, current systems and deadlines — and suggest a practical next step.",
          "Finance requirements discussion", N, "Send a short enquiry", N, "Contact us directly",
          "Phone and WhatsApp", N, N, N, "Office", "83/6 Kenesary Khan St., Office 7, Almaty, Kazakhstan")
)

EN_META = {
    "path": "/en/", "lang": "en", "template": "home",
    "title": "Management Reporting & Finance Support in Kazakhstan — Wisepoint Advisory",
    "description": "Wisepoint Advisory, Almaty: English-language management reporting, financial controlling, FP&A, cash management and financial due diligence for international and foreign-owned businesses in Kazakhstan.",
    "alternates": ALT, "cta_topic": "Finance requirements discussion",
}

# ---------------------------------------------------------------- Қазақша
KK = (
    seg(8, "Қазақстандағы бизнеске арналған қаржылық кеңес беру", "Бизнес өсті.", "Енді оған жүйе қажет.",
        "Кәсіп иелеріне нақты пайданы, ақша қозғалысын және бағыттардың экономикасын көруге көмектесеміз — кейін осы көрсеткіштерді тұрақты басқару үдерісіне айналдырамыз.",
        "Қаржылық диагностикаға өтінім", "Қызметтерді көру", N,
        "Диагностика мен әдіснамадан автоматтандыруға және тұрақты қаржы комитетіне дейін.")
    + seg(22, "Деректерді қаржылық көрініске айналдыру сызбасы", "Бірыңғай қаржылық көрініс", "Өзекті",
          N, "Банктер", N, N,
          "Әдіснама", "Деректер → шешімдер", "бірыңғай қағидалар · жауапкершілік · басқару циклі",
          N, N, "Пайда", N, N, "Ақша", N, N, N,
          "Жоспар-факт", "Қаржы комитеті", "Шешімдерді бақылау")
    + seg(8, "20 жылдан астам", "корпоративтік қаржы саласында", "Есептер · Бюджеттер · Дашбордтар",
          "бірыңғай қаржы жүйесінде", N, "әдіснама және автоматтандыру", "Нәтижеге дейін", "тек ұсынымдар емес")
    + seg(22, "01 / Біз қашан қажетпіз", "Сандар бар. Басқаруға қажетті жауаптар жоқ.",
          "Әдетте бізге есеп үшін емес, ақшаға, өсуге немесе меншік иесінің жүктемесіне әсер етіп отырған қайшылықты түсіну үшін жүгінеді.",
          N, "Пайда бар.", "Ақша неге жоқ?",
          "Қаржылық нәтиже, қорлар, дебиторлық берешек және ақша ағындарының байланысын талдаймыз.",
          N, "Қай бағыт шынымен табыс әкеледі?",
          "Өнімдердің, бөлімшелердің, филиалдардың, жобалардың және сату арналарының экономикасын құрамыз.",
          N, "Бизнестің келесі өсу кезеңіне мүмкіндігі жете ме?",
          "Сценарийлерді, қаржыландыру қажеттілігін және шешімдердің капиталға әсерін модельдейміз.",
          N, "Неліктен әртүрлі есептерге сенуге болмайды?",
          "Бүкіл команда үшін бірыңғай қағидалар мен басқарушылық көрсеткіштердің бір нұсқасын орнатамыз.",
          N, "Бизнес ақшаны қай жерде байқатпай жоғалтады?",
          "Маржаны, бағаны, шығындарды, айналымдылықты, қаржы циклін және ауытқуларды тексереміз.",
          N, "Әр төлемді жеке бақылауды қалай тоқтатуға болады?",
          "Төлем күнтізбесін, лимиттерді, рөлдерді және тұрақты қаржылық басқару циклін құрамыз.")
    + seg(3, "02 / Қызметтер", "Бір күрделі міндеттен — жұмыс істейтін қаржы жүйесіне дейін.",
          "Диагностикадан, жеке жобадан немесе тұрақты сүйемелдеуден бастай аламыз. Жұмыс форматы дайын пакетке емес, бизнестің нақты жағдайына қарай анықталады.")
    + seg(14, N, "Негізгі практика", "Басқарушылық есепті қою және автоматтандыру",
          "Қаржылық архитектураны жобалап, деректерді байланыстырамыз және меншік иесі шешім қабылдауда пайдалана алатын тұрақты есептілікті іске қосамыз.",
          "Нәтиже", "P&amp;L, Cash Flow және басқарушылық баланс — бірыңғай логикада", "Құрамы", N,
          "есеп жүйелері мен дереккөздерді диагностикалау;", "басқарушылық есеп саясаты және аналитика;",
          "үш қаржылық есептің архитектурасы;", "бюджеттеу және жоспар-факт;",
          "1С-пен интеграция және автоматтандыру;", "регламенттер, рөлдер және команданы оқыту.")
    + seg(12, N, "Бизнестің қаржылық аудиті",
          "Қаржылық жағдайды бағалап, негізгі тәуекелдерді, есептілік бұрмалануларын және бизнестің басқарылуын шектейтін себептерді анықтаймыз.",
          "Нәтиже", "Мәселелер картасы және өзгерістердің басым жол картасы", "Құрамы", N,
          "есептілік пен деректер сапасын талдау;", "пайда мен ақша ағындарын тексеру;",
          "айналым капиталы және қаржылық тәуекелдер;", "меншік иесімен және командамен сұхбат;",
          "қорытындылар мен іс-қимыл жоспары.")
    + seg(12, N, "Бюджеттеу және қаржылық жоспарлау",
          "Қаржы жоспарларын жұмыс құралына айналдырамыз: ақша қажеттілігін алдын ала көруге, төлемдерді басқаруға және бюджеттің орындалуын бақылауға көмектесеміз.",
          "Нәтиже", "Ақша ағынының болжамы, төлем күнтізбесі және бақыланатын бюджет", "Құрамы", N,
          "кірістер мен шығыстар бюджеті;", "ақша қозғалысының бюджеті;",
          "төлем күнтізбесі және өтімділік болжамы;", "төлемдерді келісу қағидалары;",
          "жоспар-факт талдауы және сценарийлер.")
    + seg(12, N, "Қаржылық модельдеу және бизнесті бағалау",
          "Өсу, инвестиция, қаржыландыру немесе мәміле үшін стратегия мен негізгі болжамдарды қаржылық модельге айналдырамыз.",
          "Нәтиже", "Сценарийлер, капитал қажеттілігі және негізделген құн", "Құрамы", N,
          "операциялық және қаржылық модель;", "сценарийлік және сезімталдық талдауы;",
          "P&amp;L, Cash Flow және Balance болжамы;", "бизнесті бағалау;",
          "банкке немесе инвесторға арналған материалдар.")
    + seg(13, N, "Аутсорсингтегі қаржы директоры",
          "Толық ішкі функцияны бірден құрмай-ақ, жоғары деңгейдегі қаржылық басқаруды іске қосамыз.",
          "Нәтиже", "Меншік иесінің қаржылық серіктесі және қабылданған шешімдерді бақылау", "Құрамы", N,
          "қаржылық жоспарлау;", "қазынашылық және төлем күнтізбесі;", "басқарушылық есептілік;",
          "қаржы комитеттері;", "меншік иесінің шешімдерін қолдау;", "ішкі қаржы командасын дамыту.")
    + seg(19, "03 / Тәсіл", "Алдымен бизнес логикасы. Содан кейін есептер мен технологиялар.",
          "Дұрыс емес әдіснаманы автоматтандыру қате сандарды тек жылдамырақ шығарады. Сондықтан әр жоба төрт жүйелі кезеңнен өтеді.",
          N, "Диагностика", "Сандар қажет болатын шешімдерді анықтаймыз",
          "Бизнес-модельді, меншік иесінің сұрақтарын, дереккөздерді және қолданыстағы үдерістерді зерттейміз.",
          N, "Жобалау", "Қаржылық архитектураны құрамыз",
          "Есеп қағидаларын, аналитика, есептер, бюджеттер және жауапкершілік құрылымын қалыптастырамыз.",
          N, "Енгізу", "Деректерді біріктіріп, автоматтандырамыз",
          "Үдерістер мен құралдарды баптап, сандарды тексереміз және алғашқы кезеңді жабамыз.",
          N, "Басқару", "Сандарды тұрақты шешімдерге енгіземіз",
          "Жоспар-факт талдауын және қаржы комитеттерін өткізіп, қабылданған шешімдердің орындалуын бақылаймыз.")
    + seg(13, "Практикалық кейс", "Сауда + өндіріс",
          "Компания бес жыл бойы өсті, бірақ меншік иелері оның қанша табыс табатынын білмеді.",
          "Топ жиһаз фурнитурасын көтерме және бөлшек саудада сатып, жеке өндірісті дамытты. Деректер бірнеше 1С базасында сақталды.",
          "Бірыңғай модель нені көрсетті",
          "Нақты таза пайданы есептедік", "алдыңғы үш жылға бірыңғай қағидалар бойынша.",
          "Бағыттардың экономикасын бөлдік", "және өндірістік бөлімшенің шығынды екенін анықтадық.",
          "Баланс ішіндегі ақшаны таптық", "жинақталған пайданың барлығы тауарлық қорлардың өсуіне байланып қалған.",
          "Негізгі нәтиже",
          "Меншік иелері тағы бір кесте емес, пайданың неліктен бос ақшаға айналмайтынын түсіндіретін нақты жауап алды.")
    + seg(12, "04 / Технологиялар", "Құрал міндетке сай таңдалады. Керісінше емес.",
          "Клиенттің қолданыстағы цифрлық ортасымен жұмыс істеп, қажетсіз күрделіліксіз сенімді нәтиже беретін шешімдерді ұсынамыз.",
          "Технология әдіснаманы бекітеді, қол еңбегін және жеке Excel-файлдарға тәуелділікті азайтады. Кәсіби жауапкершілік қаржы кеңесшісінде қалады.",
          "Дереккөздер", "1С · банктер · CRM · Excel", "Өңдеу", "Бірыңғай қағидалар және деректерді тексеру",
          "Орта", "BI және мамандандырылған платформалар", "Нәтиже", "Есептер · жоспарлар · шешімдер · бақылау")
    + seg(14, "Бекет Нұрғалиев, Wisepoint Advisory басқарушы серіктесі", "Басқарушы серіктес", "Бекет Нұрғалиев",
          "Қаржы басшысы және кеңесші", "05 / Компания туралы",
          "Өсіп келе жатқан ШОБ-қа бейімделген жоғары деңгейдегі қаржылық сараптама.",
          "Wisepoint Advisory басқарушы серіктесі Бекет Нұрғалиев — корпоративтік қаржы саласында 20 жылдан астам тәжірибесі бар сарапшы. Өндірістік, аграрлық және сауда компанияларында қаржы директоры болды, Toyota Tsusho компаниясында жұмыс істеді, BI Group-та қаржылық есептілік пен бюджеттеуді басқарды, Deloitte және PwC компанияларында мәмілелерді сүйемелдеді.",
          "Бүгінде Бекет өсіп келе жатқан бизнес иелеріне басқарушылық есеп, жоспарлау және қаржылық бақылаудың ашық жүйесін құруға көмектеседі. Қаржы саласындағы MBA дәрежесіне ие.",
          "Корпоративтік қаржы", "Басқарушылық есеп", N, N, "1С және BI", "Қаржылық модельдер")
    + seg(12, N, "Қаржылық шындық", "Нақты көрініс күткен нәтижеден өзгеше болса да, оны ашық көрсетеміз.",
          N, "Есеп емес, нәтиже", "Жұмысты файлдар санымен емес, басқарудағы өзгерістермен бағалаймыз.",
          N, "Жеке ерлік емес, жүйе", "Бизнес бір адамға тәуелді болмауы үшін қағидаларды, рөлдерді және үдерістерді бекітеміз.",
          N, "Тәуелсіздік", "Шешімдер мен ұсынымдарды әдіснама және клиенттің мүддесі айқындайды.")
    + seg(16, "06 / Кәсіби орта", "Күшті мамандар бір фирма ретінде жұмыс істегенде көбірек құндылық жасайды.",
          "Болашақ серіктестерге", "Жеке практиканы жалғыз дамытпау",
          "Бірыңғай әдіснама, бренд, технологиялық орта, құзырет орталықтары және ортақ сапа стандарты.",
          "Серіктестік", "Серіктестікті талқылау", "Серіктестікті талқылау", N,
          "Болашақ қызметкерлерге", "Бизнес иелерінің нақты міндеттерімен жұмыс істеу",
          "Басқарушылық есеп, қаржылық талдау, 1С, BI және жобалық енгізу практикасы.",
          "Командадағы жұмыс", "Командамен танысу", "Командамен танысу", N)
    + seg(14, "Алғашқы әңгіме", "Бизнесіңізге қаржылық диагностика жүргізуге өтінім.",
          "Алғашқы кездесуде мәселенің деректерде, әдіснамада, үдерістерде, командада немесе құралдарда екенін анықтап, келесі тиімді қадамды ұсынамыз.",
          "Қаржылық диагностика", N, "Қысқа өтінімді толтыру", N, "Тікелей байланысу",
          "Телефон және WhatsApp", N, N, N, "Мекенжай", "Алматы қ., Кенесары хан көшесі, 83/6, 7-кеңсе")
)

KK_META = {
    "path": "/kk/", "lang": "kk", "template": "home",
    "title": "Қазақстандағы бизнеске арналған қаржылық консалтинг — Wisepoint Advisory",
    "description": "Wisepoint Advisory (Алматы): басқарушылық есепті қою және автоматтандыру, бюджеттеу, қаржылық модельдеу, аутсорсингтегі қаржы директоры. Қаржылық диагностикаға өтінім қалдырыңыз.",
    "alternates": ALT, "cta_topic": "Қаржылық диагностика",
}

# ---------------------------------------------------------------- 中文
ZH = (
    seg(8, "哈萨克斯坦财务报告与财务支持", "扎根哈萨克斯坦。", "让管理层与总部清晰掌握财务情况。",
        "面向在哈萨克斯坦运营的国际企业和外资企业，提供英文管理报告、财务控制与 FP&amp;A 服务。我们将本地会计数据转化为可靠的报告、预测和决策依据。",
        "沟通您的报告需求", "查看服务", N, "从本地1C和银行数据，到稳定的月度报告与预测流程。")
    + seg(22, "从本地财务数据到管理报告的流程", "管理层可用的财务视图", "最新",
          "1C / ERP", "银行", N, N,
          "报告逻辑", "本地数据 → 管理洞察", "统一口径 · 控制机制 · 明确责任",
          N, N, "经营表现", N, N, "流动性", N, N, "资本",
          "报告包", "预测", "管理行动")
    + seg(8, "20年以上", "企业财务经验", "月度报告", "以英文编制", "1C · Excel · BI", "数据与自动化", "本地执行", "国际化沟通")
    + seg(22, "01 / 何时需要我们", "本地数据，管理层需要的答案。",
          "国际企业通常并不需要另一张表格，而是需要及时、一致，并且本地管理层和总部都能信赖的财务信息。",
          N, "月度报告是否延迟或难以核对？", "", "我们建立可靠的关账与报告日程、明确责任，并形成统一的管理报告包。",
          N, "法定会计是否无法解释经营表现？", "我们将本地会计数据转化为管理损益表、现金流量表、资产负债表及运营指标。",
          N, "管理层能否信赖预算与预测？", "我们建立基于业务驱动因素的计划、滚动预测和与决策相连接的差异分析。",
          N, "是否能够提前看清流动性？", "我们建立现金预测、付款计划以及短中期资金需求的控制机制。",
          N, "是否正在准备投资、收购或融资？", "我们分析财务表现、数据质量、风险及价值驱动因素，为决策提供依据。",
          N, "本地财务团队是否需要英文高级支持？", "我们连接本地数据与流程，并满足股东、管理层和总部的报告要求。")
    + seg(3, "02 / 服务", "可靠的财务信息，形成可持续运行的管理流程。",
          "合作可以从专项审阅、实施项目或持续月度支持开始。服务范围根据您的报告要求、本地系统和决策周期量身确定。")
    + seg(14, N, "核心服务", "管理报告与自动化",
          "我们基于本地会计和运营数据，设计并运行英文月度管理报告包，确保口径清晰、控制有效并按期交付。",
          "交付成果", "可核对的损益表、现金流量表、资产负债表及管理仪表盘", "服务范围", N,
          "报告要求与关账日程；", "从1C或ERP到管理报告的映射；", "损益表、现金流量表和资产负债表；",
          "管理仪表盘与财务解读；", "数据验证与勾稽核对；", "使用Excel、BI及专业平台实现自动化。")
    + seg(12, N, "财务控制与 FP&amp;A", "我们连接预算、预测和实际结果，帮助管理层理解差异、检验假设并提前采取行动。",
          "交付成果", "规范的计划、预测和业绩复盘流程", "服务范围", N,
          "年度预算与滚动预测；", "基于驱动因素的计划；", "预算与实际差异分析；", "情景与敏感性分析；",
          "管理层财务解读；</li><li>月度经营复盘支持。")
    + seg(12, N, "现金与流动性管理", "我们提高未来资金需求的可见度，并为付款、营运资本和融资决策建立实用的控制机制。",
          "交付成果", "现金预测、付款日历和可控的流动性", "服务范围", N,
          "短中期现金预测；", "付款日历与审批规则；", "营运资本分析；", "应收、应付和存货驱动因素；",
          "流动性情景分析；</li><li>资金需求可见度。")
    + seg(12, N, "财务尽职调查", "针对收购、投资、融资或股东审阅，我们评估盈利质量、现金流、营运资本及财务信息质量。",
          "交付成果", "清晰呈现财务风险、调整事项和关键发现", "服务范围", N,
          "盈利质量分析；", "历史财务审阅；", "净债务与营运资本；", "数据质量与会计问题；",
          "风险与红旗事项分析；</li><li>英文管理层报告。")
    + seg(13, N, "财务建模与企业估值支持", "我们建立一体化财务模型和面向决策的估值分析。如需正式估值报告，我们将协调独立持牌评估机构。",
          "交付成果", "透明的假设、情景、资本需求及估值区间", "服务范围", N,
          "一体化运营与财务模型；", "损益、现金流和资产负债预测；", "情景与敏感性分析；", "DCF及市场法估值分析；",
          "面向投资者、贷款方或股东的材料；", "必要时协调持牌评估合作伙伴。")
    + seg(19, "03 / 工作方式", "先明确报告要求，再统一数据、控制与技术。",
          "只有在口径、责任和核对机制清晰时，自动化才真正有价值。我们的工作分为四个务实阶段。",
          N, "评估", "明确决策与报告要求", "我们梳理利益相关方预期、报告时限、本地系统、数据责任人及当前问题。",
          N, "设计", "建立报告与控制框架", "我们确定报告格式、数据映射、政策、计划逻辑、职责和复核程序。",
          N, "实施", "连接、验证并自动化数据", "我们配置工具、核对输出、解决数据缺口并完成首个报告周期。",
          N, "运行", "建立稳定的月度财务周期", "我们支持报告、预测、管理层复盘及既定行动的后续跟进。")
    + seg(13, "代表性案例", "贸易 + 制造", "一家成长型集团拥有多个1C数据库，却无法可靠掌握盈利能力和现金情况。",
          "该企业同时经营批发、零售和制造业务。管理层需要跨法人主体和业务线建立统一的财务模型。",
          "一体化模型揭示了什么",
          "重建三年的真实净利润", "采用统一的管理报告逻辑。",
          "拆分各业务线经济效益", "并识别出亏损的制造单元。",
          "解释利润未转化为现金的原因", "累计利润被存货增长占用。",
          "管理成果", "企业所有者获得了经核对的经营与现金解释，而不是另一张彼此割裂的表格。")
    + seg(12, "04 / 技术", "技术应服务于财务流程，而不是定义流程。",
          "我们基于客户现有系统，为所需报告成果选择最简洁、可靠的架构。",
          "技术可以减少手工工作和对零散表格的依赖，但对口径、控制和结论的专业责任仍由财务顾问承担。",
          "数据来源", "1C · ERP · 银行 · CRM · Excel", "控制层", "数据映射 · 核对 · 数据验证",
          "交付工具", "Excel · BI · 专业平台", "输出", "报告 · 预测 · 解读 · 行动")
    + seg(14, "Wisepoint Advisory管理合伙人Beket Nurgaliyev", "管理合伙人", "Beket Nurgaliyev", "财务管理者与顾问",
          "05 / 关于我们", "资深企业财务经验，结合哈萨克斯坦本地执行能力。",
          "Wisepoint Advisory管理合伙人Beket Nurgaliyev拥有20年以上企业财务经验。他曾在制造业、农业和贸易企业担任首席财务官，任职于Toyota Tsusho，并在BI Group负责财务报告与预算管理，也曾在Deloitte和PwC参与交易支持项目。",
          "目前，他帮助管理团队在哈萨克斯坦建立可靠的报告、规划和财务控制流程。Beket拥有金融方向MBA学位。",
          "企业财务", "管理报告", N, "财务尽职调查", "1C与BI", "财务建模")
    + seg(12, N, "财务清晰度", "我们明确呈现口径、假设、核对过程和限制。",
          N, "服务于决策", "报告围绕管理决策设计，而不是以交付文件数量衡量。",
          N, "可靠流程", "明确的责任、控制和时限使报告能够稳定重复运行。",
          N, "专业独立性", "客户利益和严谨的财务方法决定我们的建议。")
    + seg(16, "06 / 本地财务伙伴", "连接哈萨克斯坦本地运营与国际利益相关方。",
          "面向国际管理层", "以总部可使用的格式呈现本地财务信息", "英文报告、财务解读及支持服务，与本地系统和经营实际相结合。",
          "面向总部的报告", "告诉我们您的财务需求", "沟通您的需求", N,
          "面向本地财务团队", "在强化现有团队的同时提供资深支持",
          "与您的会计、财务团队及外部顾问共同推进报告设计、FP&amp;A、控制和自动化。",
          "本地财务团队支持", "告诉我们您的财务需求", "讨论合作方式", N)
    + seg(14, "初步沟通", "告诉我们您在哈萨克斯坦的财务需求。",
          "首次沟通中，我们将了解利益相关方、报告要求、现有系统和时间安排，并建议可行的下一步。",
          "财务需求沟通", N, "提交简短咨询", N, "直接联系我们",
          "电话与WhatsApp", N, N, N, "办公室", "哈萨克斯坦阿拉木图市Kenesary Khan街83/6号，7号办公室")
)

ZH_META = {
    "path": "/zh/", "lang": "zh", "template": "home",
    "title": "哈萨克斯坦财务报告与财务支持 — Wisepoint Advisory",
    "description": "Wisepoint Advisory（阿拉木图）：为在哈萨克斯坦运营的国际企业和外资企业提供英文管理报告、财务控制、FP&A、现金管理和财务尽职调查服务。",
    "alternates": ALT, "cta_topic": "财务需求沟通",
}


def main():
    out = ROOT / "tools" / "i18n"
    out.mkdir(exist_ok=True)
    for lang, strings, meta in (("en", EN, EN_META), ("kk", KK, KK_META), ("zh", ZH, ZH_META)):
        path = out / f"{lang}.json"
        path.write_text(json.dumps({"meta": meta, "strings": strings}, ensure_ascii=False, indent=1), "utf-8")
        subprocess.run([sys.executable, str(ROOT / "tools" / "i18n.py"), "apply", lang, str(path)], check=True)


main()
