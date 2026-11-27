# -*- coding: utf-8 -*-
"""Официальные курсы для пересчёта рублёвых цен в гайдах в доллары и евро.

Источник — Банк России: https://www.cbr.ru/scripts/XML_daily.asp (официальные курсы на дату; та же таблица для людей —
https://www.cbr.ru/currency_base/daily/, на неё ссылаются гайды). Курс хранится в fx_rates.json вместе с датой: сборка
сайта работает и без сети, а в тексте гайда всегда видно, на какой день сделан пересчёт.

    py -3.12 fx_rates.py update     → скачать сегодняшний курс и записать fx_rates.json
    py -3.12 fx_rates.py show       → что лежит в fx_rates.json

build_guides.py сам вызывает refresh(): если курсу больше MAX_AGE_DAYS дней, пробует обновить его; нет сети — остаётся
прежний, сборка не падает.
"""
import datetime as dt
import io
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "fx_rates.json")
SOURCE = "https://www.cbr.ru/scripts/XML_daily.asp"
PAGE = "https://www.cbr.ru/currency_base/daily/"
MAX_AGE_DAYS = 30
CODES = ("USD", "EUR")


def fetch() -> dict:
    """Курс Банка России на сегодня: {"date": "2026-11-25", "rub_per": {"USD": 82.1664, "EUR": 89.8818}, …}."""
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "Mozilla/5.0 (site build; currency rates)"})
    raw = urllib.request.urlopen(req, timeout=20).read().decode("cp1251")
    m = re.search(r'<ValCurs[^>]*\bDate="(\d{2})\.(\d{2})\.(\d{4})"', raw)
    if not m:
        raise ValueError("в ответе Банка России нет даты")
    rates = {}
    for code in CODES:
        v = re.search(rf"<CharCode>{code}</CharCode>\s*<Nominal>(\d+)</Nominal>.*?<Value>([\d,]+)</Value>", raw, re.S)
        if not v:
            raise ValueError(f"в ответе Банка России нет курса {code}")
        rates[code] = round(float(v.group(2).replace(",", ".")) / int(v.group(1)), 4)
    return {"date": f"{m.group(3)}-{m.group(2)}-{m.group(1)}", "source": SOURCE, "page": PAGE, "rub_per": rates,
            "fetched": dt.date.today().isoformat()}


def load() -> dict:
    return json.load(io.open(FILE, encoding="utf-8"))


def update() -> dict:
    data = fetch()
    io.open(FILE, "w", encoding="utf-8", newline="\n").write(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    return data


def age_days(data: dict) -> int:
    return (dt.date.today() - dt.date.fromisoformat(data["date"])).days


def refresh(quiet: bool = False) -> dict:
    """Курс для сборки: свежий — как есть, старше MAX_AGE_DAYS — пробуем обновить, не вышло — прежний с предупреждением."""
    try:
        data = load()
    except (OSError, ValueError):
        data = None
    if data is not None and age_days(data) <= MAX_AGE_DAYS:
        return data
    try:
        data = update()
        if not quiet:
            print(f"fx_rates: курс Банка России обновлён на {data['date']}: {data['rub_per']}")
    except Exception as e:   # нет сети или изменился формат — сборка идёт на прежнем курсе
        if data is None:
            raise RuntimeError(f"нет fx_rates.json и не удалось скачать курс: {e}") from e
        if not quiet:
            print(f"fx_rates: ВНИМАНИЕ, курс от {data['date']} не обновился ({e}); пересчёт идёт по нему")
    return data


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "update":
        d = update()
        print(f"курс Банка России на {d['date']}: 1 USD = {d['rub_per']['USD']} ₽, 1 EUR = {d['rub_per']['EUR']} ₽ → fx_rates.json")
    else:
        d = load()
        print(f"fx_rates.json: курс на {d['date']} ({age_days(d)} дн. назад): {d['rub_per']}; источник {d['source']}")
