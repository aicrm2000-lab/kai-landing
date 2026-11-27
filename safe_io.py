# -*- coding: utf-8 -*-
"""Запись файлов сборки с повтором.

Windows иногда несколько сотен миллисекунд держит только что переписанный файл (антивирус, индексатор, локальный
сервер предпросмотра), и следующий open(..., "w") отвечает OSError: [Errno 22]. Сборка переписывает сотни страниц
подряд, поэтому 20.11 и 25.11.2026 она падала на случайном файле. install() подменяет io.open: открытие на запись
повторяется до 10 раз с паузой, чтение не трогается. Скрипты сборки пишут через io.open, так что хватает одного вызова
в начале сборки.
"""
import io
import time

_orig = io.open


def _open(file, mode="r", *args, **kwargs):
    if "w" not in mode and "a" not in mode:
        return _orig(file, mode, *args, **kwargs)
    for attempt in range(10):
        try:
            return _orig(file, mode, *args, **kwargs)
        except OSError:
            if attempt == 9:
                raise
            time.sleep(0.4)


def install() -> None:
    if io.open is not _open:
        io.open = _open
