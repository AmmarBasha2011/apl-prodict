"""مولّد تلقائياً — مكتبة prodict لـ APL.

مكتبة prodict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prodict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRODICT_FUNCS = {
    "بروديكت_بروديكت": "prodict.Prodict",
    "بروديكت_بروديكت_إلى_قاموس": "prodict.Prodict.to_dict",
    "بروديكت_بروديكت_اتر_أنواع": "prodict.Prodict.attr_types",
    "بروديكت_بروديكت_اتر_ناميس": "prodict.Prodict.attr_names",
    "بروديكت_بروديكت_اتر_نوع": "prodict.Prodict.attr_type",
    "بروديكت_بروديكت_اتر_يملك_افتراضي_قيمة": "prodict.Prodict.attr_has_default_value",
    "بروديكت_بروديكت_جلب_اتر_افتراضي_قيمة": "prodict.Prodict.get_attr_default_value",
    "بروديكت_بروديكت_جلب_كونستروكتور": "prodict.Prodict.get_constructor",
    "بروديكت_بروديكت_ضبط_اتريبوت": "prodict.Prodict.set_attribute",
    "بروديكت_بروديكت_ضبط_اتريبوتيس": "prodict.Prodict.set_attributes",
    "بروديكت_بروديكت_ضبط_افتراضي": "prodict.Prodict.set_default",
    "بروديكت_بروديكت_فروم_قاموس": "prodict.Prodict.from_dict",
    "بروديكت_بروديكت_يملك_اتر": "prodict.Prodict.has_attr",
    "بروديكت_بروديكت_ينيت": "prodict.Prodict.init",
    "بروديكت_جينيريك_ميتا": "prodict.GenericMeta",
}

PRODICT_CONSTS = {
}

IMPORT_MODULES = ['prodict']
IMPORT_CHECK = r"(?<![\w.])(?:prodict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRODICT_HELP = [
    "# prodict - مكتبة prodict للغة APL",
]

_PRODICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prodict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRODICT_CONSTS:
        return PRODICT_CONSTS[word]
    if word in PRODICT_FUNCS:
        return PRODICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRODICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRODICT_TOKEN.sub(_prodict_replace, text)
