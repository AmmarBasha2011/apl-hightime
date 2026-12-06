"""مولّد تلقائياً — مكتبة hightime لـ APL.

مكتبة hightime للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hightime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIGHTIME_FUNCS = {
    "هيغتيم_تاريخ_ووقت": "hightime.datetime",
    "هيغتيم_تاريخ_ووقت_استيميزون": "hightime.datetime.astimezone",
    "هيغتيم_تاريخ_ووقت_ريبلاك": "hightime.datetime.replace",
    "هيغتيم_تاريخ_ووقت_فرومتيميستامب": "hightime.datetime.fromtimestamp",
    "هيغتيم_تاريخ_ووقت_وتكفرومتيميستامب": "hightime.datetime.utcfromtimestamp",
    "هيغتيم_تاريخ_ووقت_يسوفورمات": "hightime.datetime.isoformat",
    "هيغتيم_فرق_زمني": "hightime.timedelta",
    "هيغتيم_فرق_زمني_إجمالي_ثوانٍ": "hightime.timedelta.total_seconds",
    "هيغتيم_فرق_زمني_بريسيسيون_إجمالي_ثوانٍ": "hightime.timedelta.precision_total_seconds",
}

HIGHTIME_CONSTS = {
}

IMPORT_MODULES = ['hightime']
IMPORT_CHECK = r"(?<![\w.])(?:hightime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIGHTIME_HELP = [
    "# hightime - مكتبة hightime للغة APL",
]

_HIGHTIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hightime_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIGHTIME_CONSTS:
        return HIGHTIME_CONSTS[word]
    if word in HIGHTIME_FUNCS:
        return HIGHTIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIGHTIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIGHTIME_TOKEN.sub(_hightime_replace, text)
