"""مولّد تلقائياً — مكتبة ewoksorange لـ APL.

مكتبة ewoksorange للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ewoksorange، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EWOKSORANGE_FUNCS = {
    "يوكسورانج_بكج_ميتا_جلب_ديستريبوتيون": "ewoksorange.pkg_meta.get_distribution",
    "يوكسورانج_بكج_ميتا_جلب_ديستريبوتيون_اسم": "ewoksorange.pkg_meta.get_distribution_name",
    "يوكسورانج_ديسكوفيري_ويدجيت_ديسكوفيري": "ewoksorange.discovery.widget_discovery",
    "يوكسورانج_ينجين_ورانج_وركفلو_ينجين": "ewoksorange.engine.OrangeWorkflowEngine",
    "يوكسورانج_ينجين_ورانج_وركفلو_ينجين_جلب_جراف_ريبريسينتاتيون": "ewoksorange.engine.OrangeWorkflowEngine.get_graph_representation",
    "يوكسورانج_ينجين_ورانج_وركفلو_ينجين_ديسيرياليز_جراف": "ewoksorange.engine.OrangeWorkflowEngine.deserialize_graph",
    "يوكسورانج_ينجين_ورانج_وركفلو_ينجين_سيرياليز_جراف": "ewoksorange.engine.OrangeWorkflowEngine.serialize_graph",
    "يوكسورانج_ينجين_ورانج_وركفلو_ينجين_يكسيكوت_جراف": "ewoksorange.engine.OrangeWorkflowEngine.execute_graph",
}

EWOKSORANGE_CONSTS = {
}

IMPORT_MODULES = ['ewoksorange', 'ewoksorange.discovery', 'ewoksorange.engine', 'ewoksorange.pkg_meta']
IMPORT_CHECK = r"(?<![\w.])(?:ewoksorange)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EWOKSORANGE_HELP = [
    "# ewoksorange - مكتبة ewoksorange للغة APL",
]

_EWOKSORANGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ewoksorange_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EWOKSORANGE_CONSTS:
        return EWOKSORANGE_CONSTS[word]
    if word in EWOKSORANGE_FUNCS:
        return EWOKSORANGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EWOKSORANGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EWOKSORANGE_TOKEN.sub(_ewoksorange_replace, text)
