# -*- coding: utf-8 -*-
"""Цены в гайдах: метки {{px:имя}} → числа из prices.json и пересчёт по официальному курсу (fx_rates.py).

Зачем метки. Гайды собираются на 12 языках, а словари переводов сверяют цифры строка в строку: поменялась цена — нужен
новый перевод каждой строки с ней. Метка в тексте не меняется никогда, поэтому раз в год достаточно поправить
prices.json и пересобрать сайт: цифры и пересчёт в доллары и евро обновятся во всех языках сами.

    render(html, lang)   → текст с подставленными числами в формате языка (1,825 / 1 825 / 1.825)
    stale()              → предупреждение, если с проверки цен прошёл год
    py -3.12 price_tokens.py            → таблица всех меток и их значений
    py -3.12 price_tokens.py check      → код 1, если цены пора перепроверить или в гайдах есть неизвестная метка

Метка даёт только число, диапазон или дату; знак валюты ($, €, ₽) стоит в тексте рядом и переводится вместе с ним.
"""
import datetime as dt
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN_RE = re.compile(r"\{\{px:([a-z0-9_]+)\}\}")
NBSP = " "
THOUSANDS = {"en": ",", "ru": NBSP, "uk": NBSP, "be": NBSP, "fr": NBSP, "pl": NBSP}        # остальным языкам — точка
# Даты пишем словами, как их пишут переводчики в остальном тексте страницы («25 novembre 2026», а не 25/11/2026).
MONTHS = {
    "en": ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"),
    "ru": ("января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"),
    "uk": ("січня", "лютого", "березня", "квітня", "травня", "червня", "липня", "серпня", "вересня", "жовтня", "листопада", "грудня"),
    "be": ("студзеня", "лютага", "сакавіка", "красавіка", "мая", "чэрвеня", "ліпеня", "жніўня", "верасня", "кастрычніка", "лістапада", "снежня"),
    "pl": ("stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"),
    "de": ("Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"),
    "fr": ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"),
    "es": ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"),
    "pt": ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"),
    "it": ("gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"),
    "tr": ("Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"),
    "ro": ("ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie", "august", "septembrie", "octombrie", "noiembrie", "decembrie"),
}
_VALUES = None


def near(x: float) -> int:
    """Пересчитанная сумма — круглая: до 1000 кратно 5, до 10 000 кратно 10, дальше кратно 100 (в тексте стоит «≈»)."""
    step = 5 if x < 1000 else 10 if x < 10000 else 100
    return int(round(x / step) * step)


def values() -> dict:
    """имя метки → ("int" | "money" | "range" | "date" | "rate", значение)"""
    global _VALUES
    if _VALUES is not None:
        return _VALUES
    import fx_rates
    p = json.load(io.open(os.path.join(HERE, "prices.json"), encoding="utf-8"))
    fx = fx_rates.refresh(quiet=True)
    usd, eur = fx["rub_per"]["USD"], fx["rub_per"]["EUR"]
    v = {"checked": ("date", p["checked"]), "review_by": ("date", p["review_by"]),
         "fx_date": ("date", fx["date"]), "fx_usd": ("rate", usd), "fx_eur": ("rate", eur)}
    k = p["kommo"]
    v["kommo_trial_days"], v["kommo_min_months"] = ("int", k["trial_days"]), ("int", k["min_months"])
    for name, plan in k["plans"].items():
        for term in ("6", "9", "12", "24"):
            v[f"kommo_{name}_usd_{term}"] = ("money", plan["usd_month"][term])
            v[f"kommo_{name}_eur_{term}"] = ("money", plan["eur_month"][term])
            v[f"kommo_{name}_tot_usd_{term}"] = ("int", plan["usd_total"][term])
            v[f"kommo_{name}_tot_eur_{term}"] = ("int", plan["eur_total"][term])
        v[f"kommo_{name}_leads"], v[f"kommo_{name}_credits"] = ("int", plan["leads"]), ("int", plan["ai_credits"])
        if "ai_agents" in plan:
            v[f"kommo_{name}_agents"] = ("int", plan["ai_agents"])
    # пример расчёта в гайде: команда из трёх человек на Advanced с оплатой за год
    v["kommo_ex_users"] = ("int", 3)
    v["kommo_ex_total"] = ("int", 3 * k["plans"]["adv"]["usd_total"]["12"])
    a = p["amocrm"]
    v["amo_trial_days"], v["amo_min_months"] = ("int", a["trial_days"]), ("int", a["min_months"])
    for name, rub in a["rub_month"].items():
        v[f"amo_{name}_rub"] = ("int", rub)
        v[f"amo_{name}_usd"], v[f"amo_{name}_eur"] = ("cents", rub / usd), ("cents", rub / eur)
    v["amo_micro_rub"] = ("int", a["micro_rub_year"])
    v["amo_micro_usd"], v["amo_micro_eur"] = ("int", near(a["micro_rub_year"] / usd)), ("int", near(a["micro_rub_year"] / eur))
    r = p["integrator_ru"]["rub"]
    for name, rub in r.items():
        v[f"integ_{name}_rub"] = ("int", rub)
        v[f"integ_{name}_usd"], v[f"integ_{name}_eur"] = ("int", near(rub / usd)), ("int", near(rub / eur))
    v["integ_rub"] = ("range", (r["min"], r["max"]))
    v["integ_usd"] = ("range", (near(r["min"] / usd), near(r["max"] / usd)))
    v["integ_eur"] = ("range", (near(r["min"] / eur), near(r["max"] / eur)))
    _VALUES = v
    return v


def _int(n: int, lang: str) -> str:
    s = f"{int(n):,}"
    return s.replace(",", THOUSANDS.get(lang, "."))


def _dec(x: float, lang: str, digits: int) -> str:
    whole, frac = f"{x:.{digits}f}".split(".")
    return _int(int(whole), lang) + ("." if lang == "en" else ",") + frac


def _date(iso: str, lang: str) -> str:
    d = dt.date.fromisoformat(iso)
    m = MONTHS[lang][d.month - 1]
    if lang == "en":
        return f"{m} {d.day}, {d.year}"
    if lang == "de":
        return f"{d.day}. {m} {d.year}"
    if lang in ("es", "pt"):
        return f"{d.day} de {m} de {d.year}"
    day = "1er" if lang == "fr" and d.day == 1 else "1º" if lang == "it" and d.day == 1 else str(d.day)
    return f"{day} {m} {d.year}"


def fmt(name: str, lang: str) -> str:
    kind, val = values()[name]
    if kind == "int":
        return _int(val, lang)
    if kind == "money":                       # цена как на сайте продавца: 25, 22.22, 37.50
        return _int(val, lang) if float(val) == int(val) else _dec(val, lang, 2)
    if kind == "cents":                       # пересчёт небольшой суммы: всегда с копейками
        return _dec(val, lang, 2)
    if kind == "rate":
        return _dec(val, lang, 2)
    if kind == "range":
        return _int(val[0], lang) + "–" + _int(val[1], lang)
    if kind == "date":
        return _date(val, lang)
    raise ValueError(kind)


def render(html: str, lang: str) -> str:
    """Подставить числа вместо меток. Неизвестная метка — ошибка: молча оставить «{{px:…}}» на странице нельзя."""
    if "{{px:" not in html:
        return html
    known = values()

    def sub(m):
        if m.group(1) not in known:
            raise KeyError(f"неизвестная метка цены {m.group(0)} (язык {lang}); имена — py -3.12 price_tokens.py")
        return fmt(m.group(1), lang)
    out = TOKEN_RE.sub(sub, html)
    if "{{px:" in out:
        raise ValueError(f"в тексте осталась испорченная метка цены (язык {lang}): {out[out.index('{{px:'):][:60]}")
    return out


def stale(today: dt.date = None) -> str:
    """Пустая строка, пока цены свежие; иначе — что делать."""
    p = json.load(io.open(os.path.join(HERE, "prices.json"), encoding="utf-8"))
    today = today or dt.date.today()
    if today <= dt.date.fromisoformat(p["review_by"]):
        return ""
    return (f"ЦЕНЫ В ГАЙДАХ ПОРА ПЕРЕПРОВЕРИТЬ: последняя проверка {p['checked']}, срок был {p['review_by']}. "
            "Порядок — в PRICES.md (сверить prices.json с источниками, обновить даты, py -3.12 fx_rates.py update, пересобрать).")


def used_tokens() -> dict:
    """метка → в скольких гайдах встречается (по guides.json)"""
    out = {}
    for g in json.load(io.open(os.path.join(HERE, "guides.json"), encoding="utf-8")):
        for name in set(TOKEN_RE.findall(g["html_ru"] + g["html_en"])):
            out[name] = out.get(name, 0) + 1
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    used = used_tokens()
    unknown = sorted(set(used) - set(values()))
    if cmd == "check":
        warn = stale()
        for line in ([warn] if warn else []) + [f"неизвестная метка в guides.json: {{{{px:{n}}}}}" for n in unknown]:
            print(line)
        sys.exit(1 if warn or unknown else 0)
    for name in sorted(values()):
        print(f"{{{{px:{name}}}}}".ljust(34), fmt(name, "en").ljust(20), fmt(name, "ru").ljust(20), f"гайдов: {used.get(name, 0)}")
    print(stale() or f"цены проверены {values()['checked'][1]}, следующая проверка до {values()['review_by'][1]}")
    if unknown:
        print("НЕИЗВЕСТНЫЕ МЕТКИ:", unknown)
