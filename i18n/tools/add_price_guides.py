# -*- coding: utf-8 -*-
"""Гайды по запросам из Search Console (25.11.2026) → guides.json (RU + EN):

  kommo-crm-pricing                            цены Kommo и amoCRM, стоимость настройки
  connect-pipedrive-to-chatgpt-copilot-claude  способы подключить Pipedrive к ИИ-ассистентам

и правка цены интегратора в четырёх старых гайдах: вместо «150–400 тыс. ₽» без источника — цифры из публичного обзора
с пересчётом в доллары и евро по курсу Банка России.

Все цены стоят метками {{px:…}} (price_tokens.py): числа берутся из prices.json при сборке. Факты и источники:
  Kommo      https://www.kommo.com/pricing/                       (проверено 25.11.2026)
  amoCRM     https://www.amocrm.ru/buy/
  курс       https://www.cbr.ru/currency_base/daily/
  интегратор https://vc.ru/marketing/2949862-stoimost-vnedreniya-amocrm
  Pipedrive  https://www.pipedrive.com/en/features/mcp-server, пресс-релиз 30.06.2026,
             support.pipedrive.com/en/article/mcp-chatgpt, /mcp-claude, /mcp-tools (обновлены 04.11.2026)
  Microsoft  https://learn.microsoft.com/en-us/connectors/pipedrive/,
             https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp
  Kai        гайд pipedrive-ai-assistant (факты из кода бота), тарифы billing

Запуск повторяемый: py -3.12 i18n/tools/add_price_guides.py — гайд с тем же slug заменяется, правки не дублируются.
"""
import io
import json
import os

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATE = "2026-11-25"
DATE_RU, DATE_EN = "25 ноября 2026", "November 25, 2026"
BASE = "https://aii-crm.com/"
VC = "https://vc.ru/marketing/2949862-stoimost-vnedreniya-amocrm"
CBR = "https://www.cbr.ru/currency_base/daily/"
KOMMO = "https://www.kommo.com/pricing/"
AMO = "https://www.amocrm.ru/buy/"
PD_MCP = "https://www.pipedrive.com/en/features/mcp-server"
PD_NEWS = "https://www.pipedrive.com/en/newsroom/pipedrive-launches-native-mcp-server-bringing-crm-workflows-directly-into-ai-assistants"
PD_GPT = "https://support.pipedrive.com/en/article/mcp-chatgpt"
PD_CLAUDE = "https://support.pipedrive.com/en/article/mcp-claude"
PD_TOOLS = "https://support.pipedrive.com/en/article/mcp-tools"
MS_CONN = "https://learn.microsoft.com/en-us/connectors/pipedrive/"
MS_MCP = "https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp"
MCP_URL = "https://mcp.pipedrive.ai/mcp"
INSTALL_PD = "https://app.aii-crm.com/install/pipedrive"


def common(lang: str, slug: str, crumb: str) -> dict:
    ru = lang == "ru"
    other = f"{BASE}guides/en/{slug}.html" if ru else f"{BASE}guides/{slug}.html"
    return {
        "author": "Команда Kai" if ru else "Kai Team", "home": "Kai — на главную" if ru else "Kai — home",
        "nav": "Навигация" if ru else "Navigation", "site": "Сайт" if ru else "Website", "bot": "Telegram-бот" if ru else "Telegram bot",
        "other": "EN" if ru else "RU", "other_lang": "en" if ru else "ru", "crumbs": "Хлебные крошки" if ru else "Breadcrumbs",
        "guides": "Гайды" if ru else "Guides", "crumb": crumb, "breadcrumb_guides": "Гайды" if ru else "Guides",
        "guides_url": f"{BASE}guides/" if ru else f"{BASE}guides/en/",
        "footer": (f'© 2026 Kai · <a href="{BASE}">Главная</a> · <a href="{BASE}privacy.html">Конфиденциальность</a> · '
                   f'<a href="{BASE}terms.html">Условия</a> · <a href="{other}">English version</a>') if ru else
                  (f'© 2026 Kai · <a href="{BASE}">Home</a> · <a href="{BASE}privacy-en.html">Privacy</a> · '
                   f'<a href="{BASE}terms-en.html">Terms</a> · <a href="{other}">Русская версия</a>'),
    }


# ══════════════════════════════════════════════════════════════════ 1. Цены Kommo и amoCRM
P_SLUG = "kommo-crm-pricing"
P_T = {
    "ru": dict(common("ru", P_SLUG, "Цены Kommo CRM"),
               title="Цены Kommo CRM в 2026: тарифы, оплата и стоимость настройки",
               desc=("Тарифы Kommo в 2026: Base, Advanced, Pro и Enterprise, цена за пользователя по срокам оплаты, что входит, "
                     "цены amoCRM в рублях и стоимость настройки."),
               keywords="цены Kommo CRM, тарифы Kommo, стоимость Kommo, сколько стоит Kommo, цены amoCRM, тарифы amoCRM, стоимость настройки Kommo"),
    "en": dict(common("en", P_SLUG, "Kommo CRM pricing"),
               title="Kommo CRM pricing 2026: plans, prices and setup cost",
               desc=("Kommo plans in 2026: Base, Advanced, Pro and Enterprise, price per user by billing period, what is included, "
                     "amoCRM prices in rubles and the cost of setup."),
               keywords="Kommo pricing, Kommo CRM price, Kommo plans, Kommo cost per user, amoCRM pricing, Kommo setup cost"),
}
P_FAQ = {
    "ru": [
        ("Сколько стоит Kommo за пользователя?",
         "При оплате за 6 месяцев Kommo стоит ${{px:kommo_base_usd_6}} (Base), ${{px:kommo_adv_usd_6}} (Advanced) и ${{px:kommo_pro_usd_6}} (Pro) "
         "за пользователя в месяц. При оплате за 2 года цена снижается до ${{px:kommo_base_usd_24}}, ${{px:kommo_adv_usd_24}} и "
         "${{px:kommo_pro_usd_24}}. Цена Enterprise считается индивидуально."),
        ("Можно ли платить за Kommo помесячно?",
         "Нет. Минимальный срок подписки 6 месяцев, ещё можно оплатить 9, 12 или 24 месяца."),
        ("Есть ли у Kommo бесплатный тариф?",
         "Бесплатного тарифа нет. Есть пробный период {{px:kommo_trial_days}} дней с полным доступом и без карты; хранилище файлов на это время ограничено 10 ГБ."),
        ("В какой валюте Kommo берёт оплату?",
         "Только в долларах США. Цены в евро, фунтах и реалах на сайте показаны для справки. Официальный партнёр может продать Kommo в твоей валюте."),
        ("Сколько стоит amoCRM в долларах и евро?",
         "amoCRM продаётся в рублях: {{px:amo_basic_rub}} ₽, {{px:amo_adv_rub}} ₽ и {{px:amo_pro_rub}} ₽ за пользователя в месяц. "
         "По курсу Банка России на {{px:fx_date}} это около ${{px:amo_basic_usd}}, ${{px:amo_adv_usd}} и ${{px:amo_pro_usd}}, "
         "или €{{px:amo_basic_eur}}, €{{px:amo_adv_eur}} и €{{px:amo_pro_eur}}."),
        ("Входит ли настройка в цену Kommo?",
         "Нет. Тариф оплачивает лицензию. Воронки, поля и автоматизации настраиваешь ты сам, партнёр или Kai по сообщению в чате, от €29 в месяц."),
    ],
    "en": [
        ("How much does Kommo cost per user?",
         "With 6-month billing Kommo costs ${{px:kommo_base_usd_6}} (Base), ${{px:kommo_adv_usd_6}} (Advanced) and ${{px:kommo_pro_usd_6}} (Pro) "
         "per user per month. Paying for 2 years lowers it to ${{px:kommo_base_usd_24}}, ${{px:kommo_adv_usd_24}} and "
         "${{px:kommo_pro_usd_24}}. Enterprise is priced individually."),
        ("Can I pay for Kommo monthly?",
         "No. The minimum subscription period is 6 months; you can also pay for 9, 12 or 24 months."),
        ("Does Kommo have a free plan?",
         "There is no free plan. There is a {{px:kommo_trial_days}}-day trial with full access and no credit card; media storage in the trial is limited to 10 GB."),
        ("What currency does Kommo charge in?",
         "US dollars only. Euro, pound and real prices on the site are shown for reference. An official partner may resell Kommo in your currency."),
        ("How much does amoCRM cost in dollars and euros?",
         "amoCRM is priced in rubles: {{px:amo_basic_rub}} ₽, {{px:amo_adv_rub}} ₽ and {{px:amo_pro_rub}} ₽ per user per month. "
         "At the Bank of Russia rate on {{px:fx_date}} that is about ${{px:amo_basic_usd}}, ${{px:amo_adv_usd}} and ${{px:amo_pro_usd}}, "
         "or €{{px:amo_basic_eur}}, €{{px:amo_adv_eur}} and €{{px:amo_pro_eur}}."),
        ("Is setup included in the Kommo price?",
         "No. The plan pays for the licence. Pipelines, fields and automations are set up by you, by a partner, or by Kai from a chat message, from €29 per month."),
    ],
}


def _kommo_rows(kind: str) -> str:
    """строки таблиц Kommo: month — цена в месяц, total — итог за срок в долларах и евро"""
    out = []
    for key, name in (("base", "Base"), ("adv", "Advanced"), ("pro", "Pro")):
        if kind == "month":
            cells = "".join(f"<td>${{{{px:kommo_{key}_usd_{t}}}}}</td>" for t in ("6", "9", "12", "24"))
        else:
            cells = "".join(f"<td>${{{{px:kommo_{key}_tot_usd_{t}}}}} · €{{{{px:kommo_{key}_tot_eur_{t}}}}}</td>" for t in ("6", "9", "12", "24"))
        out.append(f"    <tr><td>{name}</td>{cells}</tr>")
    return "\n".join(out)


def _amo_rows(names) -> str:
    return "\n".join(f"    <tr><td>{label}</td><td>{{{{px:amo_{key}_rub}}}} ₽</td><td>≈ ${{{{px:amo_{key}_usd}}}}</td><td>≈ €{{{{px:amo_{key}_eur}}}}</td></tr>"
                     for key, label in names)


P_BODY = {
    "ru": """<h1>{TITLE}</h1>
<p class="meta">Цены проверены {{px:checked}} · Команда Kai · 6 минут чтения</p>

<p class="lead">У Kommo четыре тарифа: Base, Advanced, Pro и Enterprise. При самой короткой оплате, за 6 месяцев, они стоят ${{px:kommo_base_usd_6}}, ${{px:kommo_adv_usd_6}} и ${{px:kommo_pro_usd_6}} за пользователя в месяц, цена Enterprise считается индивидуально. Счёт Kommo выставляет только в долларах США, помесячной оплаты нет, пробный период длится {{px:kommo_trial_days}} дней и не требует карты. Ниже все цены по срокам оплаты, что входит в каждый тариф, цены amoCRM в рублях и сколько стоит настройка сверх лицензии.</p>

<section class="tldr" aria-label="Коротко">
  <h2>Коротко</h2>
  <ul>
    <li>Base ${{px:kommo_base_usd_6}}, Advanced ${{px:kommo_adv_usd_6}}, Pro ${{px:kommo_pro_usd_6}} за пользователя в месяц при оплате за 6 месяцев. Оплата за 9, 12 или 24 месяца снижает цену, до ${{px:kommo_base_usd_24}}, ${{px:kommo_adv_usd_24}} и ${{px:kommo_pro_usd_24}} в месяц.</li>
    <li>Kommo берёт оплату только в долларах США. Цены в евро на его сайте показаны для справки и пересчитываются при оплате.</li>
    <li>Все пользователи аккаунта должны быть на одном тарифе. Необязательных доплат две: ИИ-кредиты сверх тарифа и платные сторонние интеграции.</li>
    <li>amoCRM продаётся в рублях: {{px:amo_basic_rub}} ₽, {{px:amo_adv_rub}} ₽ и {{px:amo_pro_rub}} ₽ за пользователя в месяц.</li>
    <li>Настройка в лицензию не входит. Её можно сделать самому, заказать у партнёра или поручить Kai: от €29 в месяц, 3 дня триала.</li>
  </ul>
</section>

<h2>Тарифы и цены Kommo</h2>
<p>Цена за пользователя в месяц в долларах США, по срокам оплаты. Источник: <a href="KOMMO_URL">официальная страница цен Kommo</a>.</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Тариф</th><th>6 месяцев</th><th>9 месяцев</th><th>1 год</th><th>2 года</th></tr></thead>
  <tbody>
KOMMO_MONTH
    <tr><td>Enterprise</td><td colspan="4">Цена считается индивидуально</td></tr>
  </tbody>
</table>
</div>
<p>Платишь ты сразу за весь срок. Итог за одного пользователя, в долларах и в евро:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Тариф</th><th>6 месяцев</th><th>9 месяцев</th><th>1 год</th><th>2 года</th></tr></thead>
  <tbody>
KOMMO_TOTAL
  </tbody>
</table>
</div>
<p>Суммы в евро Kommo показывает для справки. Списание идёт в долларах, поэтому итог в твоей валюте зависит от курса банка.</p>

<h2>Что входит в каждый тариф</h2>
<div class="table-wrap">
<table>
  <thead><tr><th>Что сравниваем</th><th>Base</th><th>Advanced</th><th>Pro</th></tr></thead>
  <tbody>
    <tr><td>Лидов на пользователя</td><td>{{px:kommo_base_leads}}</td><td>{{px:kommo_adv_leads}}</td><td>{{px:kommo_pro_leads}}</td></tr>
    <tr><td>ИИ-кредитов на пользователя в месяц</td><td>{{px:kommo_base_credits}}</td><td>{{px:kommo_adv_credits}}</td><td>{{px:kommo_pro_credits}}</td></tr>
    <tr><td>ИИ-агенты</td><td>—</td><td>до {{px:kommo_adv_agents}}</td><td>до {{px:kommo_pro_agents}}</td></tr>
    <tr><td>Главное в тарифе</td><td>Воронки, общий инбокс, подсказки и сводки от ИИ</td><td>Автоматизация воронки, рассылки, боты без кода</td><td>Страницы записи, аудитории для рекламных кабинетов, аналитика продаж и маркетинга, каналы без ограничений</td></tr>
  </tbody>
</table>
</div>
<p>Enterprise добавляет единый вход (SSO), SLA, резервные копии по расписанию и личного менеджера. Его цена зависит от состава работ.</p>

<h2>За что ещё придётся платить</h2>
<ul>
  <li><strong>Обязательных доплат нет.</strong> По словам Kommo, цена тарифа покрывает все основные функции. Платными остаются сторонние интеграции и ИИ-кредиты сверх тарифа.</li>
  <li><strong>ИИ-кредиты.</strong> Начисляются каждый месяц на каждое место и на следующий месяц не переносятся. Когда они заканчиваются, покупаешь пакет кредитов, добавляешь места или переходишь на тариф выше.</li>
  <li><strong>Один тариф на всех.</strong> Все платные пользователи аккаунта должны быть на одном тарифе. Бесплатные пользователи есть, но видят и ведут только те карточки клиентов, которыми с ними поделились.</li>
  <li><strong>Отмена.</strong> Отменить подписку можно в любой момент, она закончится вместе с оплаченным сроком.</li>
  <li><strong>Оплата.</strong> Картой или через PayPal, в долларах США. Официальный партнёр может продать Kommo в твоей валюте.</li>
</ul>

<h2>Как посчитать настоящую стоимость</h2>
<p>Умножь итог за пользователя на число мест. Команда из {{px:kommo_ex_users}} человек на Advanced с оплатой за год: {{px:kommo_ex_users}} × ${{px:kommo_adv_tot_usd_12}} = ${{px:kommo_ex_total}} сразу. Та же команда с оплатой дважды по 6 месяцев отдаст за год больше, поэтому сначала реши, на какой срок готов подписаться.</p>

<h2>Цены amoCRM в рублях</h2>
<p>amoCRM и Kommo делает один разработчик: в подвале обоих сайтов стоит один и тот же копирайт QSOFT. amoCRM продаётся в рублях (на странице цен есть ещё тенге и сумы), Kommo — международный продукт с ценами в долларах. Цены amoCRM за пользователя в месяц, без НДС, с <a href="AMO_URL">официальной страницы цен amoCRM</a>:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Тариф</th><th>За пользователя в месяц</th><th>В долларах</th><th>В евро</th></tr></thead>
  <tbody>
AMO_ROWS
  </tbody>
</table>
</div>
<p>Доллары и евро пересчитаны по официальному курсу <a href="CBR_URL">Банка России</a> на {{px:fx_date}}: $1 = {{px:fx_usd}} ₽, €1 = {{px:fx_eur}} ₽. Подписка у amoCRM от {{px:amo_min_months}} месяцев, помесячной оплаты нет, пробный период {{px:amo_trial_days}} дней. Пакет «Микро-бизнес» на двух пользователей стоит {{px:amo_micro_rub}} ₽ в год (≈ ${{px:amo_micro_usd}} или €{{px:amo_micro_eur}}).</p>

<h2>Сколько стоит настройка</h2>
<p>Лицензия даёт пустую CRM. Воронки, поля, автоматизации и интеграции нужно настроить. Способов три:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Способ</th><th>Срок</th><th>Стоимость</th></tr></thead>
  <tbody>
    <tr><td>Самому</td><td>От вечера до недели</td><td>Твоё время</td></tr>
    <tr><td>Партнёр или интегратор</td><td>1–8 недель</td><td>В России от {{px:integ_min_rub}} ₽ за минимальную настройку до {{px:integ_max_rub}} ₽ и выше за сложную (≈ ${{px:integ_usd}} или €{{px:integ_eur}})</td></tr>
    <tr><td>Kai</td><td>Один разговор</td><td>Start €29, Pro €59, Max €119 в месяц; 3 дня триала без карты</td></tr>
  </tbody>
</table>
</div>
<p>Цифры по партнёрам взяты из <a href="VC_URL">публичного обзора цен одного из интеграторов amoCRM</a> (vc.ru, июнь 2026): около {{px:integ_min_rub}} ₽ за минимальный пакет за 1–2 недели, около {{px:integ_std_rub}} ₽ за стандартный за 3–4 недели и от {{px:integ_max_rub}} ₽ за сложный за 5–8 недель. Это цены одного подрядчика, а не среднее по рынку: запроси смету под свою задачу.</p>
<p>С Kai ты описываешь бизнес в чате, в Telegram или в браузере. Kai задаёт вопросы, показывает план и собирает воронку, поля и автоматизации в Kommo или amoCRM через официальный API. Пример сообщения:</p>
<pre>Мы продаём оборудование компаниям. Собери в Kommo воронку: Новый лид → Квалификация → Демо → КП → Договор → Оплата. Добавь поле «Бюджет» и список «Источник», а когда сделка переходит на этап КП, ставь менеджеру задачу.</pre>
<p>По теме: <a href="https://aii-crm.com/guides/kommo-ai-tools-compared.html">Kommo AI agent, Copilot, Salesbot или Kai</a> и <a href="https://aii-crm.com/guides/kommo-automation-no-developer.html">автоматизации в Kommo без разработчика</a>.</p>

<h2>Частые вопросы</h2>
<div class="faq">
{FAQ}
</div>

<h2>Источники и как мы обновляем цены</h2>
<ul>
  <li><a href="KOMMO_URL">Цены Kommo</a>: тарифы, сроки оплаты, лимиты и ответы на вопросы.</li>
  <li><a href="AMO_URL">Цены amoCRM</a>: рублёвые тарифы и пакеты.</li>
  <li><a href="CBR_URL">Официальные курсы валют Банка России</a>: пересчёт рублей в доллары и евро.</li>
  <li><a href="VC_URL">Обзор цен на внедрение amoCRM</a> (vc.ru, июнь 2026): пакеты интегратора.</li>
</ul>
<p>Все цифры проверены {{px:checked}}. Мы сверяем их с источниками раз в год, следующая проверка до {{px:review_by}}. Продавцы меняют цены без предупреждения, поэтому перед оплатой сверь сумму на сайте продавца.</p>

<h2>Что дальше</h2>
<p>Открой пробный период Kommo, подключи аккаунт к Kai и попроси собрать воронку под твой процесс. За 3 дня триала Kai видно, сколько настройки останется на тебе.</p>
<div class="cta">
  <a class="btn btn-primary" href="https://t.me/aiicrm_bot">Попробовать в Telegram</a>
  <a class="btn btn-secondary" href="https://app.aii-crm.com/chat?lang=ru">Открыть веб-чат</a>
</div>

<p class="author">Автор: команда Kai · Обновлено <time datetime="DATE_ISO">DATE_RU</time> · Цены Kommo и amoCRM устанавливает их разработчик и может изменить в любой момент.</p>""",

    "en": """<h1>{TITLE}</h1>
<p class="meta">Prices checked on {{px:checked}} · Kai Team · 6 min read</p>

<p class="lead">Kommo has four plans: Base, Advanced, Pro and Enterprise. With the shortest billing period, 6 months, they cost ${{px:kommo_base_usd_6}}, ${{px:kommo_adv_usd_6}} and ${{px:kommo_pro_usd_6}} per user per month, and Enterprise is priced individually. Kommo bills in US dollars only, there is no monthly payment, and the trial lasts {{px:kommo_trial_days}} days and needs no card. Below are all prices by billing period, what each plan includes, amoCRM prices in rubles and what the setup costs on top of the licence.</p>

<section class="tldr" aria-label="TL;DR">
  <h2>TL;DR</h2>
  <ul>
    <li>Base ${{px:kommo_base_usd_6}}, Advanced ${{px:kommo_adv_usd_6}}, Pro ${{px:kommo_pro_usd_6}} per user per month when you pay for 6 months. Paying for 9, 12 or 24 months lowers the price, down to ${{px:kommo_base_usd_24}}, ${{px:kommo_adv_usd_24}} and ${{px:kommo_pro_usd_24}} per month.</li>
    <li>Kommo charges in US dollars only. Euro prices on its site are shown for reference and converted at checkout.</li>
    <li>Every user on the account must be on the same plan. There are two optional extras: AI credits beyond the plan and paid third-party integrations.</li>
    <li>amoCRM is sold in rubles: {{px:amo_basic_rub}} ₽, {{px:amo_adv_rub}} ₽ and {{px:amo_pro_rub}} ₽ per user per month.</li>
    <li>Setup is not part of the licence. You can do it yourself, hire a partner or ask Kai: from €29 per month, 3-day trial.</li>
  </ul>
</section>

<h2>Kommo plans and prices</h2>
<p>Price per user per month in US dollars, by billing period. Source: the <a href="KOMMO_URL">official Kommo pricing page</a>.</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Plan</th><th>6 months</th><th>9 months</th><th>1 year</th><th>2 years</th></tr></thead>
  <tbody>
KOMMO_MONTH
    <tr><td>Enterprise</td><td colspan="4">Priced individually</td></tr>
  </tbody>
</table>
</div>
<p>You pay for the whole period upfront. The total for one user, in dollars and in euros:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Plan</th><th>6 months</th><th>9 months</th><th>1 year</th><th>2 years</th></tr></thead>
  <tbody>
KOMMO_TOTAL
  </tbody>
</table>
</div>
<p>Kommo shows the euro amounts for reference. The charge is in dollars, so the final sum in your currency depends on your bank's rate.</p>

<h2>What each plan includes</h2>
<div class="table-wrap">
<table>
  <thead><tr><th>What we compare</th><th>Base</th><th>Advanced</th><th>Pro</th></tr></thead>
  <tbody>
    <tr><td>Leads per user</td><td>{{px:kommo_base_leads}}</td><td>{{px:kommo_adv_leads}}</td><td>{{px:kommo_pro_leads}}</td></tr>
    <tr><td>AI credits per user per month</td><td>{{px:kommo_base_credits}}</td><td>{{px:kommo_adv_credits}}</td><td>{{px:kommo_pro_credits}}</td></tr>
    <tr><td>AI agents</td><td>—</td><td>up to {{px:kommo_adv_agents}}</td><td>up to {{px:kommo_pro_agents}}</td></tr>
    <tr><td>The main thing in the plan</td><td>Pipelines, a unified inbox, AI suggestions and summaries</td><td>Pipeline automation, broadcasts, no-code bots</td><td>Booking pages, audiences for ad platforms, sales and marketing analytics, unlimited channels</td></tr>
  </tbody>
</table>
</div>
<p>Enterprise adds single sign-on (SSO), an SLA, scheduled backups and a dedicated account manager. Its price depends on the scope.</p>

<h2>What else you pay for</h2>
<ul>
  <li><strong>No mandatory extras.</strong> Kommo says the plan price covers all core features. Third-party integrations and AI credits beyond the plan stay paid.</li>
  <li><strong>AI credits.</strong> They are granted every month for every seat and do not roll over. When they run out, you buy a credit package, add seats or move to a higher plan.</li>
  <li><strong>One plan for everyone.</strong> Every paid user on the account must be on the same plan. Free users exist, but they only see and handle the client profiles shared with them.</li>
  <li><strong>Cancellation.</strong> You can cancel at any time; the subscription ends with the paid period.</li>
  <li><strong>Payment.</strong> By card or PayPal, in US dollars. An official partner may resell Kommo in your currency.</li>
</ul>

<h2>How to count the real cost</h2>
<p>Multiply the total per user by the number of seats. A team of {{px:kommo_ex_users}} on Advanced paying for a year: {{px:kommo_ex_users}} × ${{px:kommo_adv_tot_usd_12}} = ${{px:kommo_ex_total}} upfront. The same team paying for 6 months twice spends more over the year, so first decide which period you can commit to.</p>

<h2>amoCRM prices in rubles</h2>
<p>amoCRM and Kommo come from the same developer: the footers of both sites carry the same QSOFT copyright. amoCRM is sold in rubles (its price page also offers tenge and soums), and Kommo is the international product priced in dollars. amoCRM prices per user per month, without VAT, from the <a href="AMO_URL">official amoCRM price page</a>:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Plan</th><th>Per user per month</th><th>In dollars</th><th>In euros</th></tr></thead>
  <tbody>
AMO_ROWS
  </tbody>
</table>
</div>
<p>Dollars and euros are converted at the official <a href="CBR_URL">Bank of Russia</a> rate on {{px:fx_date}}: $1 = {{px:fx_usd}} ₽, €1 = {{px:fx_eur}} ₽. An amoCRM subscription starts from {{px:amo_min_months}} months, there is no monthly payment, and the trial lasts {{px:amo_trial_days}} days. The Micro-business package for two users costs {{px:amo_micro_rub}} ₽ per year (≈ ${{px:amo_micro_usd}} or €{{px:amo_micro_eur}}).</p>

<h2>What the setup costs</h2>
<p>A licence gives you an empty CRM. Pipelines, fields, automations and integrations still have to be set up. There are three ways:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Way</th><th>Time</th><th>Cost</th></tr></thead>
  <tbody>
    <tr><td>Yourself</td><td>An evening to a week</td><td>Your own time</td></tr>
    <tr><td>A partner or integrator</td><td>1–8 weeks</td><td>In Russia from {{px:integ_min_rub}} RUB for a minimal setup to {{px:integ_max_rub}} RUB and up for a complex one (≈ ${{px:integ_usd}} or €{{px:integ_eur}})</td></tr>
    <tr><td>Kai</td><td>One conversation</td><td>Start €29, Pro €59, Max €119 per month; 3-day trial, no card</td></tr>
  </tbody>
</table>
</div>
<p>The partner figures come from <a href="VC_URL">a public price overview by one amoCRM integrator</a> (vc.ru, June 2026): about {{px:integ_min_rub}} RUB for a minimal package in 1–2 weeks, about {{px:integ_std_rub}} RUB for a standard one in 3–4 weeks and from {{px:integ_max_rub}} RUB for a complex one in 5–8 weeks. These are one contractor's prices, not a market average: ask for a quote for your own task.</p>
<p>With Kai you describe the business in a chat, in Telegram or in the browser. Kai asks questions, shows a plan and builds the pipeline, fields and automations in Kommo or amoCRM through the official API. An example message:</p>
<pre>We sell equipment to companies. Build a Kommo pipeline: New lead → Qualified → Demo → Quote → Contract → Paid. Add a Budget field and a Source list, and when a deal reaches the Quote stage, create a task for the manager.</pre>
<p>Related: <a href="https://aii-crm.com/guides/en/kommo-ai-tools-compared.html">Kommo AI agent, Copilot, Salesbot or Kai</a> and <a href="https://aii-crm.com/guides/en/kommo-automation-no-developer.html">Kommo automations without a developer</a>.</p>

<h2>FAQ</h2>
<div class="faq">
{FAQ}
</div>

<h2>Sources and how we keep prices current</h2>
<ul>
  <li><a href="KOMMO_URL">Kommo pricing</a>: plans, billing periods, limits and the FAQ.</li>
  <li><a href="AMO_URL">amoCRM prices</a>: ruble plans and packages.</li>
  <li><a href="CBR_URL">Bank of Russia official exchange rates</a>: converting rubles into dollars and euros.</li>
  <li><a href="VC_URL">amoCRM implementation price overview</a> (vc.ru, June 2026): an integrator's packages.</li>
</ul>
<p>All figures were checked on {{px:checked}}. We compare them with the sources once a year; the next check is due by {{px:review_by}}. Vendors change prices without notice, so confirm the amount on the vendor's site before you pay.</p>

<h2>What next</h2>
<p>Start the Kommo trial, connect the account to Kai and ask it to build a pipeline for your process. Kai's 3-day trial shows how much setup is left for you.</p>
<div class="cta">
  <a class="btn btn-primary" href="https://t.me/aiicrm_bot">Try in Telegram</a>
  <a class="btn btn-secondary" href="https://app.aii-crm.com/chat?lang=en">Open web chat</a>
</div>

<p class="author">Author: Kai Team · Updated <time datetime="DATE_ISO">DATE_EN</time> · Kommo and amoCRM prices are set by their developer and may change at any time.</p>""",
}
AMO_NAMES = {"ru": (("basic", "Базовый"), ("adv", "Расширенный"), ("pro", "Профессиональный")),
             "en": (("basic", "Basic (Базовый)"), ("adv", "Advanced (Расширенный)"), ("pro", "Professional (Профессиональный)"))}

# ══════════════════════════════════════════════════════════════════ 2. Pipedrive + ChatGPT / Copilot / Claude
C_SLUG = "connect-pipedrive-to-chatgpt-copilot-claude"
C_T = {
    "ru": dict(common("ru", C_SLUG, "Pipedrive и ChatGPT, Copilot, Claude"),
               title="Как подключить Pipedrive к ChatGPT, Copilot и Claude: гайд 2026",
               desc=("Четыре способа подключить Pipedrive к ИИ: официальный MCP-сервер для ChatGPT и Claude, Microsoft Copilot Studio "
                     "и Kai для воронок, полей и автоматизаций."),
               keywords="подключить Pipedrive к ChatGPT, Pipedrive Copilot, Pipedrive Claude, Pipedrive MCP, ИИ для Pipedrive, Pipedrive ИИ-ассистент"),
    "en": dict(common("en", C_SLUG, "Pipedrive with ChatGPT, Copilot, Claude"),
               title="Connect Pipedrive to ChatGPT, Copilot or Claude: 2026 guide",
               desc=("Four ways to connect Pipedrive to AI: the official MCP server for ChatGPT and Claude, Microsoft Copilot Studio, "
                     "and Kai for pipelines, fields and automations."),
               keywords="connect Pipedrive to Copilot, Pipedrive to ChatGPT, Pipedrive ChatGPT integration, Pipedrive Claude, Pipedrive MCP, AI assistant connected to Pipedrive"),
}
C_FAQ = {
    "ru": [
        ("Можно ли подключить ChatGPT к Pipedrive?",
         "Да. С 30 июня 2026 года у Pipedrive есть официальный MCP-сервер. В ChatGPT он добавляется как плагин с адресом "
         "https://mcp.pipedrive.ai/mcp; по условиям Pipedrive нужен тариф ChatGPT Pro, Business, Enterprise или Edu."),
        ("Есть ли официальный коннектор Pipedrive для Microsoft Copilot?",
         "Сам Pipedrive такой коннектор не выпускает. У Microsoft есть собственный коннектор Pipedrive для Copilot Studio "
         "с шестью действиями, а ещё Copilot Studio умеет подключать MCP-сервер как инструмент."),
        ("Нужно ли доплачивать за MCP Pipedrive?",
         "Он доступен на всех тарифах Pipedrive. Использование идёт в счёт лимита токенов твоего тарифа, дополнительные токены продаются отдельно."),
        ("Могут ли ChatGPT или Claude создавать воронки и поля в Pipedrive?",
         "Через официальный MCP нет: его инструменты читают воронки, этапы и поля, но не создают их. "
         "Kai создаёт воронки, этапы и поля по сообщению в чате через API Pipedrive."),
    ],
    "en": [
        ("Can ChatGPT connect to Pipedrive?",
         "Yes. Since June 30, 2026 Pipedrive has an official MCP server. In ChatGPT you add it as a plugin with the address "
         "https://mcp.pipedrive.ai/mcp; Pipedrive requires a ChatGPT Pro, Business, Enterprise or Edu plan."),
        ("Is there an official Pipedrive connector for Microsoft Copilot?",
         "Pipedrive itself does not publish one. Microsoft has its own Pipedrive connector for Copilot Studio with six actions, "
         "and Copilot Studio can also connect an MCP server as a tool."),
        ("Does the Pipedrive MCP cost extra?",
         "It is available on every Pipedrive plan. Usage counts against the token limit of your plan, and additional tokens are sold separately."),
        ("Can ChatGPT or Claude create pipelines and custom fields in Pipedrive?",
         "Not through the official MCP: its tools read pipelines, stages and fields but do not create them. "
         "Kai creates pipelines, stages and fields from a chat message through the Pipedrive API."),
    ],
}
C_BODY = {
    "ru": """<h1>{TITLE}</h1>
<p class="meta">Обновлено DATE_RU · Команда Kai · 6 минут чтения</p>

<p class="lead">С 30 июня 2026 года у Pipedrive есть официальный MCP-сервер: он подключает ChatGPT и Claude к живым данным CRM через OAuth, на любом тарифе Pipedrive. Для Microsoft Copilot коннектора от самого Pipedrive нет, но есть два пути через Copilot Studio. У всех способов общее ограничение: официальные инструменты читают воронки и этапы, но не создают их и не создают свои поля. Эту часть закрывает Kai.</p>

<section class="tldr" aria-label="Коротко">
  <h2>Коротко</h2>
  <ul>
    <li>ChatGPT: в режиме разработчика создай плагин с адресом <code>https://mcp.pipedrive.ai/mcp</code>. Нужен тариф ChatGPT Pro, Business, Enterprise или Edu.</li>
    <li>Claude: <kbd>Customize</kbd> → <kbd>Connectors</kbd> → Pipedrive → <kbd>Connect</kbd>.</li>
    <li>Copilot: в Copilot Studio подключи либо коннектор Pipedrive от Microsoft (API-ключ, 6 действий), либо MCP-сервер как инструмент.</li>
    <li>MCP работает с записями: сделки, контакты, организации, лиды, задачи, заметки, товары, письма. Структуру он только читает.</li>
    <li>Kai собирает структуру по сообщению в чате: воронки, этапы, поля, автоматизации. От €29 в месяц, 3 дня триала.</li>
  </ul>
</section>

<h2>Четыре способа: коротко</h2>
<div class="table-wrap">
<table>
  <thead><tr><th>Способ</th><th>Кто поддерживает</th><th>Что делает ассистент</th><th>Что нужно</th></tr></thead>
  <tbody>
    <tr><td>ChatGPT и MCP Pipedrive</td><td>Pipedrive</td><td>Ищет, создаёт и меняет сделки, контакты, организации, лиды, задачи и заметки</td><td>ChatGPT Pro, Business, Enterprise или Edu и режим разработчика</td></tr>
    <tr><td>Claude и коннектор Pipedrive</td><td>Pipedrive</td><td>Те же инструменты</td><td>Право пользоваться коннекторами в Claude</td></tr>
    <tr><td>Microsoft Copilot Studio</td><td>Microsoft (коннектор) или ты сам (MCP как инструмент)</td><td>Коннектор: 6 действий со сделками и задачами</td><td>Агент в Copilot Studio; коннектор класса Premium, вход по API-ключу Pipedrive</td></tr>
    <tr><td>Kai</td><td>Kai</td><td>Собирает воронки, этапы, поля и автоматизации по событиям; ведёт сделки и задачи</td><td>Аккаунт Kai в Telegram или в браузере; от €29 в месяц</td></tr>
  </tbody>
</table>
</div>

<h2>Как подключить Pipedrive к ChatGPT</h2>
<ol>
  <li>Проверь тариф ChatGPT: Pipedrive требует Pro, Business, Enterprise или Edu.</li>
  <li>В ChatGPT открой <kbd>Security and login</kbd> и включи <kbd>Developer mode</kbd>.</li>
  <li>Перейди в <kbd>Plugins</kbd>, нажми «+» и создай плагин: назови его Pipedrive MCP, в поле <kbd>Connection</kbd> вставь <code>https://mcp.pipedrive.ai/mcp</code>.</li>
  <li>ChatGPT отправит тебя в Pipedrive. Проверь запрошенные права и нажми <kbd>Allow and install</kbd>.</li>
  <li>Перед разговором добавь плагин Pipedrive MCP в чат.</li>
</ol>
<p>Шаги взяты из <a href="PD_GPT_URL">инструкции Pipedrive для ChatGPT</a> (обновлена 4 ноября 2026 года). Ещё понадобится право ставить приложения в твоём аккаунте Pipedrive. На <a href="PD_MCP_URL">странице продукта</a> Pipedrive пишет, что он есть и в каталоге коннекторов ChatGPT без ручной настройки сервера, поэтому сначала загляни туда.</p>

<h2>Как подключить Pipedrive к Claude</h2>
<ol>
  <li>В Claude открой <kbd>Customize</kbd> и выбери <kbd>Connectors</kbd>.</li>
  <li>Найди Pipedrive и нажми <kbd>Connect</kbd>.</li>
  <li>Войди в Pipedrive, если он попросит, проверь права и нажми <kbd>Allow and install</kbd>.</li>
  <li>Открой новый чат и убедись, что Pipedrive включён.</li>
</ol>
<p>Источник: <a href="PD_CLAUDE_URL">инструкция Pipedrive для Claude</a>. Оттуда же полезная деталь: по умолчанию Claude может подгрузить в разговор не все инструменты Pipedrive, в настройках коннектора есть переключатель, который загружает все.</p>

<h2>Как подключить Pipedrive к Microsoft Copilot</h2>
<p>Pipedrive публикует инструкции только для ChatGPT и Claude. Для Copilot оба пути идут через Microsoft Copilot Studio, где ты собираешь агента и даёшь ему инструменты.</p>
<ul>
  <li><strong>Коннектор Pipedrive от Microsoft.</strong> Его выпускает Microsoft, он относится к классу Premium и входит по API-ключу Pipedrive. В нём шесть действий: добавить задачу, добавить сделку, получить сделку по номеру, получить этап по номеру, сменить этап сделки и сменить статус сделки. Ограничение: 100 вызовов API на подключение за 60 секунд. Подробности в <a href="MS_CONN_URL">справке по коннектору</a>.</li>
  <li><strong>MCP-сервер как инструмент.</strong> Copilot Studio умеет подключать агента к готовому MCP-серверу, для этого должна быть включена генеративная оркестрация. Pipedrive пишет, что его сервер работает с любым ассистентом, который поддерживает свои MCP-подключения, по адресу <code>https://mcp.pipedrive.ai/mcp</code>. Но описывает он только ChatGPT и Claude, поэтому проверь этот путь на своих данных, прежде чем на него рассчитывать. Смотри <a href="MS_MCP_URL">инструкцию Microsoft по MCP в Copilot Studio</a>.</li>
</ul>
<div class="note warn">API-ключ действует в Pipedrive от имени своего владельца. Создай его для пользователя с теми правами, которые нужны агенту, и не вставляй ключ в чаты и документы.</div>

<h2>Что MCP Pipedrive умеет и чего не умеет</h2>
<p><a href="PD_TOOLS_URL">Официальный список инструментов</a> (обновлён 4 ноября 2026 года) охватывает:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Область</th><th>Что может ассистент</th></tr></thead>
  <tbody>
    <tr><td>Сделки, контакты, организации, лиды, товары</td><td>Показать список, открыть, создать, изменить и найти; превратить лид в сделку</td></tr>
    <tr><td>Задачи и заметки</td><td>Показать список, открыть, создать и изменить</td></tr>
    <tr><td>Письма</td><td>Читать цепочки и письма, привязанные к сделке, контакту или организации; нужна синхронизация почты</td></tr>
    <tr><td>Проекты</td><td>Показать список, открыть, создать, изменить и найти; нужно дополнение Projects</td></tr>
    <tr><td>Воронки и этапы</td><td>Только чтение: этапы воронки и данные одного этапа</td></tr>
    <tr><td>Сведения об аккаунте</td><td>Только чтение: воронки с этапами, свои поля, пользователи</td></tr>
  </tbody>
</table>
</div>
<p>Инструментов, которые создают воронку, добавляют или переименовывают этап и создают своё поле, в списке нет. Ассистент работает внутри той структуры, которая у тебя уже есть. Что ещё стоит знать:</p>
<ul>
  <li>Доступ повторяет твои права в Pipedrive, а каждое действие попадает в журнал изменений.</li>
  <li>MCP доступен на всех тарифах Pipedrive. Использование идёт в счёт лимита токенов тарифа, дополнительные токены продаются отдельно.</li>
  <li>Есть и неофициальные сторонние коннекторы Pipedrive. Адрес выше ведёт на сервер, который делает и поддерживает сам Pipedrive.</li>
</ul>

<h2>Где здесь Kai</h2>
<p>Kai не плагин для ChatGPT. Это отдельный ассистент в Telegram и в браузере, который настраивает саму CRM через официальный API Pipedrive:</p>
<ul>
  <li>создаёт воронку с этапами по описанию твоего процесса продаж, добавляет, переименовывает и удаляет этапы;</li>
  <li>создаёт свои поля в сделках, контактах и организациях, включая списки вариантов;</li>
  <li>настраивает автоматизации по событиям: сделка создана или перешла на этап, и Kai ставит задачу или шлёт уведомление (с тарифа Pro);</li>
  <li>ведёт сделки, контакты, задачи и заметки и разбирает воронку.</li>
</ul>
<pre>Создай в Pipedrive воронку для B2B-продаж: Новый лид → Квалификация → Демо → КП → Переговоры → Договор. Добавь в сделки числовое поле «Бюджет» и список «Источник» с вариантами Сайт, Рекомендация, Выставка.</pre>
<p>Способы хорошо сочетаются: Kai один раз собирает воронку, поля и правила, а ChatGPT или Claude потом каждый день работают со сделками в этой структуре. Поддержка Pipedrive в Kai в бете. Тарифы: Start €29 в месяц за одну CRM, Pro €59 до трёх, Max €119 до десяти; первые 3 дня — триал без карты. Подробнее в гайде <a href="https://aii-crm.com/guides/pipedrive-ai-assistant.html">ИИ-ассистент для Pipedrive</a>.</p>

<h2>Частые вопросы</h2>
<div class="faq">
{FAQ}
</div>

<h2>Источники</h2>
<ul>
  <li><a href="PD_MCP_URL">Pipedrive MCP server</a>, страница продукта.</li>
  <li><a href="PD_NEWS_URL">Pipedrive launches native MCP server</a>, пресс-релиз от 30 июня 2026 года.</li>
  <li>База знаний Pipedrive: <a href="PD_GPT_URL">MCP для ChatGPT</a>, <a href="PD_CLAUDE_URL">MCP для Claude</a>, <a href="PD_TOOLS_URL">инструменты MCP</a>; обновлены 4 ноября 2026 года.</li>
  <li>Microsoft Learn: <a href="MS_CONN_URL">коннектор Pipedrive</a> и <a href="MS_MCP_URL">MCP в Copilot Studio</a>.</li>
</ul>
<p>Проверено DATE_RU. Pipedrive добавляет инструменты в MCP, поэтому перед планированием открой список инструментов и сверь ограничение.</p>

<h2>Что дальше</h2>
<p>Если структура в Pipedrive уже есть, подключай ChatGPT или Claude по шагам выше. Если воронку и поля ещё предстоит собрать, начни с Kai: установка по ссылке занимает минуту.</p>
<div class="cta">
  <a class="btn btn-primary" href="INSTALL_PD_URL">Установить Kai в Pipedrive</a>
  <a class="btn btn-secondary" href="https://app.aii-crm.com/chat?lang=ru">Открыть веб-чат</a>
</div>

<p class="author">Автор: команда Kai · Обновлено <time datetime="DATE_ISO">DATE_RU</time> · Возможности сторонних сервисов описаны по их документации на дату проверки.</p>""",

    "en": """<h1>{TITLE}</h1>
<p class="meta">Updated DATE_EN · Kai Team · 6 min read</p>

<p class="lead">Since June 30, 2026 Pipedrive has an official MCP server: it connects ChatGPT and Claude to live CRM data through OAuth, on every Pipedrive plan. For Microsoft Copilot there is no connector made by Pipedrive, but there are two routes through Copilot Studio. One limit is common to all of them: the official tools read pipelines and stages but do not create them, and they do not create custom fields. Kai covers that part.</p>

<section class="tldr" aria-label="TL;DR">
  <h2>TL;DR</h2>
  <ul>
    <li>ChatGPT: in developer mode, create a plugin with the address <code>https://mcp.pipedrive.ai/mcp</code>. You need a ChatGPT Pro, Business, Enterprise or Edu plan.</li>
    <li>Claude: <kbd>Customize</kbd> → <kbd>Connectors</kbd> → Pipedrive → <kbd>Connect</kbd>.</li>
    <li>Copilot: in Copilot Studio, add either Microsoft's Pipedrive connector (API key, 6 actions) or an MCP server as a tool.</li>
    <li>The MCP works with records: deals, people, organizations, leads, activities, notes, products, emails. It only reads the structure.</li>
    <li>Kai builds the structure from a chat message: pipelines, stages, fields, automations. From €29 per month, 3-day trial.</li>
  </ul>
</section>

<h2>Four ways at a glance</h2>
<div class="table-wrap">
<table>
  <thead><tr><th>Way</th><th>Who maintains it</th><th>What the assistant does</th><th>What you need</th></tr></thead>
  <tbody>
    <tr><td>ChatGPT and the Pipedrive MCP</td><td>Pipedrive</td><td>Finds, creates and updates deals, people, organizations, leads, activities and notes</td><td>ChatGPT Pro, Business, Enterprise or Edu, and developer mode</td></tr>
    <tr><td>Claude and the Pipedrive connector</td><td>Pipedrive</td><td>The same tools</td><td>Permission to use connectors in Claude</td></tr>
    <tr><td>Microsoft Copilot Studio</td><td>Microsoft (the connector) or you (MCP as a tool)</td><td>The connector: 6 actions on deals and activities</td><td>An agent in Copilot Studio; the connector is Premium class and signs in with a Pipedrive API key</td></tr>
    <tr><td>Kai</td><td>Kai</td><td>Builds pipelines, stages, fields and event automations; handles deals and activities</td><td>A Kai account in Telegram or the browser; from €29 per month</td></tr>
  </tbody>
</table>
</div>

<h2>How to connect Pipedrive to ChatGPT</h2>
<ol>
  <li>Check your ChatGPT plan: Pipedrive requires Pro, Business, Enterprise or Edu.</li>
  <li>In ChatGPT open <kbd>Security and login</kbd> and switch on <kbd>Developer mode</kbd>.</li>
  <li>Go to <kbd>Plugins</kbd>, press "+" and create a plugin: name it Pipedrive MCP and paste <code>https://mcp.pipedrive.ai/mcp</code> into the <kbd>Connection</kbd> field.</li>
  <li>ChatGPT sends you to Pipedrive. Review the requested permissions and press <kbd>Allow and install</kbd>.</li>
  <li>Before a conversation, add the Pipedrive MCP plugin to the chat.</li>
</ol>
<p>The steps follow <a href="PD_GPT_URL">Pipedrive's instructions for ChatGPT</a> (updated November 4, 2026). You also need the right to install apps in your Pipedrive account. On its <a href="PD_MCP_URL">product page</a> Pipedrive says it is also listed in the ChatGPT connector directory with no manual server setup, so look there first.</p>

<h2>How to connect Pipedrive to Claude</h2>
<ol>
  <li>In Claude open <kbd>Customize</kbd> and choose <kbd>Connectors</kbd>.</li>
  <li>Find Pipedrive and press <kbd>Connect</kbd>.</li>
  <li>Sign in to Pipedrive if it asks, review the permissions and press <kbd>Allow and install</kbd>.</li>
  <li>Open a new chat and make sure Pipedrive is switched on.</li>
</ol>
<p>Source: <a href="PD_CLAUDE_URL">Pipedrive's instructions for Claude</a>. A useful detail from there: by default Claude may not load every Pipedrive tool into a conversation, and the connector settings have a switch that loads them all.</p>

<h2>How to connect Pipedrive to Microsoft Copilot</h2>
<p>Pipedrive publishes instructions only for ChatGPT and Claude. For Copilot both routes go through Microsoft Copilot Studio, where you build an agent and give it tools.</p>
<ul>
  <li><strong>Microsoft's Pipedrive connector.</strong> Microsoft publishes it, it belongs to the Premium class and signs in with a Pipedrive API key. It has six actions: add an activity, add a deal, get a deal by id, get a stage by id, update a deal's stage and update a deal's status. The limit is 100 API calls per connection per 60 seconds. Details are in the <a href="MS_CONN_URL">connector reference</a>.</li>
  <li><strong>An MCP server as a tool.</strong> Copilot Studio can connect an agent to an existing MCP server; generative orchestration has to be switched on. Pipedrive says its server works with any assistant that supports custom MCP connections, at <code>https://mcp.pipedrive.ai/mcp</code>. But it documents only ChatGPT and Claude, so test this route on your own data before you rely on it. See <a href="MS_MCP_URL">Microsoft's guide to MCP in Copilot Studio</a>.</li>
</ul>
<div class="note warn">An API key acts in Pipedrive on behalf of its owner. Create it for a user with only the rights the agent needs, and do not paste the key into chats or documents.</div>

<h2>What the Pipedrive MCP can and cannot do</h2>
<p>The <a href="PD_TOOLS_URL">official tool list</a> (updated November 4, 2026) covers:</p>
<div class="table-wrap">
<table>
  <thead><tr><th>Area</th><th>What the assistant can do</th></tr></thead>
  <tbody>
    <tr><td>Deals, people, organizations, leads, products</td><td>List, open, create, update and search; convert a lead into a deal</td></tr>
    <tr><td>Activities and notes</td><td>List, open, create and update</td></tr>
    <tr><td>Emails</td><td>Read the threads and messages linked to a deal, person or organization; needs email sync</td></tr>
    <tr><td>Projects</td><td>List, open, create, update and search; needs the Projects add-on</td></tr>
    <tr><td>Pipelines and stages</td><td>Read only: the stages of a pipeline and the details of one stage</td></tr>
    <tr><td>Account context</td><td>Read only: pipelines with stages, custom fields, users</td></tr>
  </tbody>
</table>
</div>
<p>The list has no tools that create a pipeline, add or rename a stage, or create a custom field. The assistant works inside the structure you already have. What else is worth knowing:</p>
<ul>
  <li>Access follows your Pipedrive permissions, and every action lands in the change log.</li>
  <li>The MCP is available on every Pipedrive plan. Usage counts against the plan's token limit, and additional tokens are sold separately.</li>
  <li>Unofficial third-party Pipedrive connectors exist too. The address above leads to the server built and maintained by Pipedrive itself.</li>
</ul>

<h2>Where Kai fits</h2>
<p>Kai is not a plugin for ChatGPT. It is a separate assistant in Telegram and the browser that sets up the CRM itself through the official Pipedrive API:</p>
<ul>
  <li>creates a pipeline with stages from a description of your sales process, and adds, renames and deletes stages;</li>
  <li>creates custom fields on deals, people and organizations, including option lists;</li>
  <li>sets up event automations: a deal is created or moves to a stage, and Kai creates an activity or sends a notification (from the Pro plan);</li>
  <li>handles deals, people, activities and notes and reviews the funnel.</li>
</ul>
<pre>Create a Pipedrive pipeline for B2B sales: New lead → Qualified → Demo → Proposal → Negotiation → Contract. Add a number field Budget to deals and a list field Source with Website, Referral, Event.</pre>
<p>The ways combine well: Kai builds the pipeline, fields and rules once, and ChatGPT or Claude then work with deals in that structure every day. Pipedrive support in Kai is in beta. Plans: Start €29 per month for one CRM, Pro €59 for up to three, Max €119 for up to ten; the first 3 days are a trial without a card. More in the guide <a href="https://aii-crm.com/guides/en/pipedrive-ai-assistant.html">Pipedrive AI assistant</a>.</p>

<h2>FAQ</h2>
<div class="faq">
{FAQ}
</div>

<h2>Sources</h2>
<ul>
  <li><a href="PD_MCP_URL">Pipedrive MCP server</a>, the product page.</li>
  <li><a href="PD_NEWS_URL">Pipedrive launches native MCP server</a>, press release of June 30, 2026.</li>
  <li>Pipedrive Knowledge Base: <a href="PD_GPT_URL">MCP for ChatGPT</a>, <a href="PD_CLAUDE_URL">MCP for Claude</a>, <a href="PD_TOOLS_URL">MCP tools</a>; updated November 4, 2026.</li>
  <li>Microsoft Learn: <a href="MS_CONN_URL">the Pipedrive connector</a> and <a href="MS_MCP_URL">MCP in Copilot Studio</a>.</li>
</ul>
<p>Checked on DATE_EN. Pipedrive keeps adding tools to its MCP, so open the tool list and confirm a limit before you plan around it.</p>

<h2>What next</h2>
<p>If the structure in Pipedrive is already there, connect ChatGPT or Claude with the steps above. If the pipeline and fields are still to be built, start with Kai: installing from the link takes a minute.</p>
<div class="cta">
  <a class="btn btn-primary" href="INSTALL_PD_URL">Install Kai in Pipedrive</a>
  <a class="btn btn-secondary" href="https://app.aii-crm.com/chat?lang=en">Open web chat</a>
</div>

<p class="author">Author: Kai Team · Updated <time datetime="DATE_ISO">DATE_EN</time> · Third-party features are described from the vendors' documentation as of the check date.</p>""",
}

URLS = {"KOMMO_URL": KOMMO, "AMO_URL": AMO, "CBR_URL": CBR, "VC_URL": VC, "PD_MCP_URL": PD_MCP, "PD_NEWS_URL": PD_NEWS, "PD_GPT_URL": PD_GPT,
        "PD_CLAUDE_URL": PD_CLAUDE, "PD_TOOLS_URL": PD_TOOLS, "MS_CONN_URL": MS_CONN, "MS_MCP_URL": MS_MCP, "INSTALL_PD_URL": INSTALL_PD}

# ══════════════════════════════════════════════════════════════════ 3. Цена интегратора в старых гайдах
INTEG = {"ru": "от {{px:integ_min_rub}} до {{px:integ_max_rub}} ₽ и выше (≈ ${{px:integ_usd}} или €{{px:integ_eur}})",
         "en": "from {{px:integ_min_rub}} to {{px:integ_max_rub}} RUB and more (≈ ${{px:integ_usd}} or €{{px:integ_eur}})"}
PATCHES = {
    "amocrm-pipeline-setup": {
        "ru": [("Интегратор — обычно 3–5 недель и 150–400 тыс. ₽. Kai", "Интегратор — обычно 3–5 недель; в России это " + INTEG["ru"] + ". Kai"),
               ("<td>Типично 150–400 тыс. ₽</td>", "<td>В России от {{px:integ_min_rub}} до {{px:integ_max_rub}} ₽ и выше</td>")],
        "en": [("Integrator: typically 3–5 weeks and roughly €1,500–4,000. Kai", "Integrator: typically 3–5 weeks; in Russia " + INTEG["en"] + ". Kai"),
               ("<td>Typically €1,500–4,000</td>", "<td>In Russia from {{px:integ_min_rub}} to {{px:integ_max_rub}} RUB and more</td>")],
    },
    "kommo-automation-no-developer": {
        "ru": [("Интегратор: обычно 3–5 недель и типично 150–400 тыс. ₽ за внедрение в РФ. Kai", "Интегратор: обычно 3–5 недель; в России это " + INTEG["ru"] + ". Kai"),
               ("<td>Типично 150–400 тыс. ₽ в РФ</td>", "<td>В России от {{px:integ_min_rub}} до {{px:integ_max_rub}} ₽ и выше</td>")],
        "en": [],
    },
    "ai-assistant-for-amocrm": {
        "ru": [("интегратор в РФ — обычно 3–5 недель и 150–400 тыс. ₽;", "интегратор в России — обычно 3–5 недель и " + INTEG["ru"] + ";"),
               ("воронка за €29 и за 200 тыс. ₽ — разный", "воронка за €29 и за {{px:integ_max_rub}} ₽ — разный"),
               ("<td>Обычно 150–400 тыс. ₽, 3–5 недель</td>", "<td>В России от {{px:integ_min_rub}} до {{px:integ_max_rub}} ₽ и выше, 3–5 недель</td>")],
        "en": [("3–5 weeks and, in Russia, 150–400k RUB;", "3–5 weeks and, in Russia, " + INTEG["en"] + ";"),
               ("a pipeline for €29 and one for 200k RUB are", "a pipeline for €29 and one for {{px:integ_max_rub}} RUB are"),
               ("<td>Typically 150–400k RUB, 3–5 weeks</td>", "<td>In Russia from {{px:integ_min_rub}} to {{px:integ_max_rub}} RUB and more, 3–5 weeks</td>")],
    },
    "kommo-ai-tools-compared": {
        "ru": [("— обычно 3–5 недель и 150–400 тыс. ₽ в РФ.", "— обычно 3–5 недель; в России это " + INTEG["ru"] + "."),
               ("<td>Типично 150–400 тыс. ₽ в РФ, далее сопровождение</td>", "<td>В России от {{px:integ_min_rub}} до {{px:integ_max_rub}} ₽ и выше, далее сопровождение</td>")],
        "en": [("typically 3–5 weeks (in Russia, 150–400k RUB is a common quote).", "typically 3–5 weeks (in Russia, from {{px:integ_min_rub}} to {{px:integ_max_rub}} RUB and more, ≈ ${{px:integ_usd}} or €{{px:integ_eur}})."),
               ("<td>Region-dependent; in Russia 150–400k RUB is common</td>", "<td>Region-dependent; in Russia from {{px:integ_min_rub}} to {{px:integ_max_rub}} RUB and more</td>")],
    },
}
# сноска с источниками — одна строка на все гайды с ценой интегратора (один ключ перевода); ставится перед строкой автора
SRC_NOTE = {
    "ru": (f'<p><small>Цена интегратора — по <a href="{VC}">публичному обзору цен на внедрение amoCRM</a> одного из интеграторов (vc.ru, июнь 2026). '
           f'Пересчёт в доллары и евро — по официальному курсу <a href="{CBR}">Банка России</a> на {{{{px:fx_date}}}}. '
           'Цены проверены {{px:checked}}, мы сверяем их с источниками раз в год.</small></p>'),
    "en": (f'<p><small>The integrator price follows <a href="{VC}">a public price overview for amoCRM implementation</a> by one integrator (vc.ru, June 2026). '
           f'Dollar and euro figures are converted at the official <a href="{CBR}">Bank of Russia</a> rate on {{{{px:fx_date}}}}. '
           'Prices were checked on {{px:checked}}; we compare them with the sources once a year.</small></p>'),
}


def page(lang: str, template: str, slug: str, t: dict, faq: list, body: str) -> str:
    """страница гайда в оформлении гайда-образца: из него берутся сезонный скрипт, иконки и стили"""
    other = "en" if lang == "ru" else "ru"
    ru_url, en_url = f"{BASE}guides/{slug}.html", f"{BASE}guides/en/{slug}.html"
    url = ru_url if lang == "ru" else en_url
    assert len(t["title"]) + len(" | Kai") <= 70, (slug, lang, "title", len(t["title"]))
    assert 70 <= len(t["desc"]) <= 158, (slug, lang, "desc", len(t["desc"]))
    assert "{{px:" not in t["title"] + t["desc"], "в title и description метки цен не ставим"
    head = (f'<title>{t["title"]} | Kai</title>\n'
            f'<meta name="description" content="{t["desc"]}">\n'
            f'<meta name="keywords" content="{t["keywords"]}">\n'
            '<meta name="robots" content="index, follow">\n'
            f'<meta name="author" content="{t["author"]}">\n'
            f'<link rel="canonical" href="{url}">\n'
            f'<link rel="alternate" hreflang="ru" href="{ru_url}">\n'
            f'<link rel="alternate" hreflang="en" href="{en_url}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{ru_url}">\n'
            '<meta property="og:type" content="article">\n'
            f'<meta property="og:locale" content="{"ru_RU" if lang == "ru" else "en_US"}">\n'
            f'<meta property="og:locale:alternate" content="{"en_US" if lang == "ru" else "ru_RU"}">\n'
            '<meta property="og:site_name" content="Kai">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:title" content="{t["title"]}">\n'
            f'<meta property="og:description" content="{t["desc"]}">\n'
            '<meta property="og:image" content="https://aii-crm.com/og-image-v5.png">\n'
            f'<meta property="article:published_time" content="{DATE}">\n'
            f'<meta property="article:modified_time" content="{DATE}">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:title" content="{t["title"]}">\n'
            f'<meta name="twitter:description" content="{t["desc"]}">\n'
            '<meta name="twitter:image" content="https://aii-crm.com/og-image-v5.png">\n')
    faq_html = "\n".join(f'  <div class="faq-item">\n    <h3>{q}</h3>\n    <p>{a}</p>\n  </div>' for q, a in faq)
    body = body.replace("{TITLE}", t["title"]).replace("{FAQ}", faq_html)
    body = body.replace("DATE_ISO", DATE).replace("DATE_RU", DATE_RU).replace("DATE_EN", DATE_EN)
    for k, v in URLS.items():
        body = body.replace(k, v)
    other_url = en_url if lang == "ru" else ru_url
    header = (f'<header class="header">\n  <div class="header-in">\n    <a class="brand" href="{BASE}" aria-label="{t["home"]}">\n'
              '      <svg viewBox="0 0 48 48" aria-hidden="true"><path d="M39.21 19.58A15.84 15.84 0 1 1 23.5 8.17" fill="none" '
              'stroke="var(--accent)" stroke-width="6.72" stroke-linecap="round"/><circle cx="33.12" cy="11.44" r="3.36" '
              'fill="var(--accent-2)"/></svg>\n      Kai\n    </a>\n'
              f'    <nav class="nav" aria-label="{t["nav"]}">\n      <a href="{BASE}">{t["site"]}</a>\n'
              f'      <a href="https://t.me/aiicrm_bot">{t["bot"]}</a>\n'
              f'      <a href="{other_url}" hreflang="{other}">{t["other"]}</a>\n    </nav>\n  </div>\n</header>\n\n<main>\n<article>\n'
              f'<nav class="crumbs" aria-label="{t["crumbs"]}">\n  <a href="{BASE}">Kai</a> › '
              f'<a href="{t["guides_url"]}">{t["guides"]}</a> › {t["crumb"]}\n</nav>\n\n')
    main = header + body + "\n</article>\n</main>\n\n<footer>\n  " + t["footer"] + "\n</footer>\n\n"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "headline": t["title"], "description": t["desc"], "inLanguage": lang,
         "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": url, "image": "https://aii-crm.com/og-image-v5.png",
         "author": {"@type": "Organization", "name": "Kai", "url": BASE},
         "publisher": {"@type": "Organization", "name": "Kai", "url": BASE}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                                            for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Kai", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": t["breadcrumb_guides"], "item": f"{BASE}guides/"},
            {"@type": "ListItem", "position": 3, "name": t["title"], "item": url}]}]}
    ld_html = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + "\n</script>\n"
    pre = template[:template.index("<title>")]
    styles = template[template.index('<link rel="preconnect"'):template.index("</head>")]
    out = pre + head + styles + "</head>\n<body>\n" + main + ld_html + "</body>\n</html>\n"
    left = [k for k in list(URLS) + ["DATE_ISO", "DATE_RU", "DATE_EN", "{TITLE}", "{FAQ}", "KOMMO_MONTH", "KOMMO_TOTAL", "AMO_ROWS"] if k in out]
    assert not left, (slug, lang, "не подставлено", left)
    return out


def pricing_body(lang: str) -> str:
    return (P_BODY[lang].replace("KOMMO_MONTH", _kommo_rows("month")).replace("KOMMO_TOTAL", _kommo_rows("total"))
            .replace("AMO_ROWS", _amo_rows(AMO_NAMES[lang])))


# Первая редакция этой правки писала диапазон с хвостом «и выше» («30 000–150 000 ₽ и выше»): все переводчики отметили,
# что так не говорят ни на одном языке. Если в guides.json осталась она, сначала переводим её в нынешнюю.
UPGRADES = {"ru": [("{{px:integ_rub}} ₽ и выше", "от {{px:integ_min_rub}} до {{px:integ_max_rub}} ₽ и выше")],
            "en": [("{{px:integ_rub}} RUB and up", "from {{px:integ_min_rub}} to {{px:integ_max_rub}} RUB and more")]}


def patch(html: str, slug: str, lang: str) -> str:
    for a, b in UPGRADES[lang]:
        html = html.replace(a, b)
    for old, new in PATCHES[slug][lang]:
        if old in html:
            assert html.count(old) == 1, (slug, lang, "фрагмент встречается не один раз", old)
            html = html.replace(old, new)
        else:
            assert new in html, (slug, lang, "нет ни старого, ни нового фрагмента", old)
    if PATCHES[slug][lang] and SRC_NOTE[lang] not in html:
        anchor = '<p class="author">'
        assert html.count(anchor) == 1, (slug, lang, "строка автора", html.count(anchor))
        html = html.replace(anchor, SRC_NOTE[lang] + "\n\n" + anchor)
    return html


def main() -> None:
    p = os.path.join(HERE, "guides.json")
    g = json.load(io.open(p, encoding="utf-8"))
    tmpl = next(x for x in g if x["slug"] == "bitrix24-ai-assistant")
    new = [
        {"slug": P_SLUG, "title_ru": P_T["ru"]["title"], "title_en": P_T["en"]["title"], "desc_ru": P_T["ru"]["desc"], "desc_en": P_T["en"]["desc"],
         "html_ru": page("ru", tmpl["html_ru"], P_SLUG, P_T["ru"], P_FAQ["ru"], pricing_body("ru")),
         "html_en": page("en", tmpl["html_en"], P_SLUG, P_T["en"], P_FAQ["en"], pricing_body("en")),
         "prompts": ["сколько стоит Kommo CRM", "тарифы Kommo 2026", "Kommo pricing per user", "ціни Kommo CRM", "сколько стоит amoCRM в долларах"]},
        {"slug": C_SLUG, "title_ru": C_T["ru"]["title"], "title_en": C_T["en"]["title"], "desc_ru": C_T["ru"]["desc"], "desc_en": C_T["en"]["desc"],
         "html_ru": page("ru", tmpl["html_ru"], C_SLUG, C_T["ru"], C_FAQ["ru"], C_BODY["ru"]),
         "html_en": page("en", tmpl["html_en"], C_SLUG, C_T["en"], C_FAQ["en"], C_BODY["en"]),
         "prompts": ["connect Pipedrive to Copilot", "Pipedrive to ChatGPT", "как подключить Pipedrive к ChatGPT", "Pipedrive MCP server"]},
    ]
    for n in new:
        i = next((k for k, x in enumerate(g) if x["slug"] == n["slug"]), None)
        if i is None:
            g.append(n)
        else:
            g[i] = n
    for x in g:
        if x["slug"] in PATCHES:
            for lang in ("ru", "en"):
                x["html_" + lang] = patch(x["html_" + lang], x["slug"], lang)
    io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(g, ensure_ascii=False, indent=1))
    print("guides.json:", len(g), "гайдов;", ", ".join(n["slug"] for n in new), "+ цена интегратора в", len(PATCHES), "гайдах")


if __name__ == "__main__":
    main()
