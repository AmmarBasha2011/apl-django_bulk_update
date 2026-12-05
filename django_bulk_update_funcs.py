"""مولّد تلقائياً — مكتبة django_bulk_update لـ APL.

مكتبة django_bulk_update للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_bulk_update، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_BULK_UPDATE_FUNCS = {
    "دجانجو_بولك_حدّث_كويري_بولك_حدّث_كويري_ضبط": "django_bulk_update.query.BulkUpdateQuerySet",
    "دجانجو_بولك_حدّث_كويري_بولك_حدّث_كويري_ضبط_بولك_حدّث": "django_bulk_update.query.BulkUpdateQuerySet.bulk_update",
    "دجانجو_بولك_حدّث_ماناجير_بولك_حدّث_ماناجير": "django_bulk_update.manager.BulkUpdateManager",
    "دجانجو_بولك_حدّث_هيلبير_بولك_حدّث": "django_bulk_update.helper.bulk_update",
    "دجانجو_بولك_حدّث_هيلبير_جراوبير": "django_bulk_update.helper.grouper",
    "دجانجو_بولك_حدّث_هيلبير_جلب_فيلدس": "django_bulk_update.helper.get_fields",
    "دجانجو_بولك_حدّث_هيلبير_سطّح": "django_bulk_update.helper.flatten",
    "دجانجو_بولك_حدّث_هيلبير_فاليدات_فيلدس": "django_bulk_update.helper.validate_fields",
}

DJANGO_BULK_UPDATE_CONSTS = {
}

IMPORT_MODULES = ['django_bulk_update', 'django_bulk_update.helper', 'django_bulk_update.manager', 'django_bulk_update.query']
IMPORT_CHECK = r"(?<![\w.])(?:django_bulk_update)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_BULK_UPDATE_HELP = [
    "# django_bulk_update - مكتبة django_bulk_update للغة APL",
]

_DJANGO_BULK_UPDATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_bulk_update_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_BULK_UPDATE_CONSTS:
        return DJANGO_BULK_UPDATE_CONSTS[word]
    if word in DJANGO_BULK_UPDATE_FUNCS:
        return DJANGO_BULK_UPDATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_BULK_UPDATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_BULK_UPDATE_TOKEN.sub(_django_bulk_update_replace, text)
