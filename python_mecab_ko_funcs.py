"""مولّد تلقائياً — مكتبة python_mecab_ko لـ APL.

مكتبة mecab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mecab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_MECAB_KO_FUNCS = {
    "ميكاب_أنواع_ديكتيوناري": "mecab.types.Dictionary",
    "ميكاب_أنواع_سبان": "mecab.types.Span",
    "ميكاب_أنواع_فيتور": "mecab.types.Feature",
    "ميكاب_أنواع_مورفيم": "mecab.types.Morpheme",
    "ميكاب_ميكاب_مي_كاب": "mecab.mecab.MeCab",
    "ميكاب_ميكاب_مي_كاب_بارس": "mecab.mecab.MeCab.parse",
    "ميكاب_ميكاب_مي_كاب_بوس": "mecab.mecab.MeCab.pos",
    "ميكاب_ميكاب_مي_كاب_خطأ": "mecab.mecab.MeCabError",
    "ميكاب_ميكاب_مي_كاب_مورفس": "mecab.mecab.MeCab.morphs",
    "ميكاب_ميكاب_مي_كاب_ناونس": "mecab.mecab.MeCab.nouns",
    "ميكاب_وتيلس_إلى_كسف": "mecab.utils.to_csv",
    "ميكاب_وتيلس_إنشاء_لاتيك": "mecab.utils.create_lattice",
    "ميكاب_وتيلس_ينسور_قائمة": "mecab.utils.ensure_list",
}

PYTHON_MECAB_KO_CONSTS = {
}

IMPORT_MODULES = ['mecab', 'mecab.mecab', 'mecab.types', 'mecab.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mecab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_MECAB_KO_HELP = [
    "# python_mecab_ko - مكتبة mecab للغة APL",
]

_PYTHON_MECAB_KO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_mecab_ko_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_MECAB_KO_CONSTS:
        return PYTHON_MECAB_KO_CONSTS[word]
    if word in PYTHON_MECAB_KO_FUNCS:
        return PYTHON_MECAB_KO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_MECAB_KO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_MECAB_KO_TOKEN.sub(_python_mecab_ko_replace, text)
