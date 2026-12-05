"""مولّد تلقائياً — مكتبة untangle لـ APL.

مكتبة untangle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية untangle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNTANGLE_FUNCS = {
    "ونتانجل_بارس": "untangle.parse",
    "ونتانجل_هاندلير": "untangle.Handler",
    "ونتانجل_هاندلير_بدء_يليمينت": "untangle.Handler.startElement",
    "ونتانجل_هاندلير_تشاراكتيرس": "untangle.Handler.characters",
    "ونتانجل_هاندلير_نهاية_يليمينت": "untangle.Handler.endElement",
    "ونتانجل_هل_نص": "untangle.is_string",
    "ونتانجل_هل_ورل": "untangle.is_url",
    "ونتانجل_يليمينت": "untangle.Element",
    "ونتانجل_يليمينت_أضف_تشيلد": "untangle.Element.add_child",
    "ونتانجل_يليمينت_أضف_كداتا": "untangle.Element.add_cdata",
    "ونتانجل_يليمينت_جلب_اتريبوت": "untangle.Element.get_attribute",
    "ونتانجل_يليمينت_جلب_يليمينتس": "untangle.Element.get_elements",
}

UNTANGLE_CONSTS = {
}

IMPORT_MODULES = ['untangle']
IMPORT_CHECK = r"(?<![\w.])(?:untangle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNTANGLE_HELP = [
    "# untangle - مكتبة untangle للغة APL",
]

_UNTANGLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _untangle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNTANGLE_CONSTS:
        return UNTANGLE_CONSTS[word]
    if word in UNTANGLE_FUNCS:
        return UNTANGLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNTANGLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNTANGLE_TOKEN.sub(_untangle_replace, text)
