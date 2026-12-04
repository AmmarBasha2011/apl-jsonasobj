"""مولّد تلقائياً — مكتبة jsonasobj لـ APL.

مكتبة jsonasobj للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonasobj، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONASOBJ_FUNCS = {
    "جسوناسوبج_جسونوبج_اس_جسون": "jsonasobj.jsonobj.as_json",
    "جسوناسوبج_جسونوبج_اس_جسون_وبج": "jsonasobj.jsonobj.as_json_obj",
    "جسوناسوبج_جسونوبج_اس_قائمة": "jsonasobj.jsonobj.as_list",
    "جسوناسوبج_جسونوبج_اس_قاموس": "jsonasobj.jsonobj.as_dict",
    "جسوناسوبج_جسونوبج_جسون_وبج": "jsonasobj.jsonobj.JsonObj",
    "جسوناسوبج_جسونوبج_جلب": "jsonasobj.jsonobj.get",
    "جسوناسوبج_جسونوبج_حمّل": "jsonasobj.jsonobj.load",
    "جسوناسوبج_جسونوبج_ضبط_افتراضي": "jsonasobj.jsonobj.setdefault",
    "جسوناسوبج_جسونوبج_عناصر": "jsonasobj.jsonobj.items",
    "جسوناسوبج_جسونوبج_لودس": "jsonasobj.jsonobj.loads",
    "جسوناسوبج_يكستينديدناميسباك_يكستينديد_ناميسباك": "jsonasobj.extendednamespace.ExtendedNamespace",
}

JSONASOBJ_CONSTS = {
}

IMPORT_MODULES = ['jsonasobj', 'jsonasobj.extendednamespace', 'jsonasobj.jsonobj']
IMPORT_CHECK = r"(?<![\w.])(?:jsonasobj)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONASOBJ_HELP = [
    "# jsonasobj - مكتبة jsonasobj للغة APL",
]

_JSONASOBJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonasobj_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONASOBJ_CONSTS:
        return JSONASOBJ_CONSTS[word]
    if word in JSONASOBJ_FUNCS:
        return JSONASOBJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONASOBJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONASOBJ_TOKEN.sub(_jsonasobj_replace, text)
