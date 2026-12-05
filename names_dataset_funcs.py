"""مولّد تلقائياً — مكتبة names_dataset لـ APL.

مكتبة names_dataset للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية names_dataset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NAMES_DATASET_FUNCS = {
    "ناميس_داتاسيت_ند_ف_3_اسم_داتاسيت": "names_dataset.nd_v3.NameDataset",
    "ناميس_داتاسيت_ند_ف_3_اسم_داتاسيت_اوتو_كومبليت": "names_dataset.nd_v3.NameDataset.auto_complete",
    "ناميس_داتاسيت_ند_ف_3_اسم_داتاسيت_جلب_توب_ناميس": "names_dataset.nd_v3.NameDataset.get_top_names",
    "ناميس_داتاسيت_ند_ف_3_اسم_داتاسيت_جلب_كاونتري_كوديس": "names_dataset.nd_v3.NameDataset.get_country_codes",
    "ناميس_داتاسيت_ند_ف_3_اسم_داتاسيت_سيرتش": "names_dataset.nd_v3.NameDataset.search",
    "ناميس_داتاسيت_ند_ف_3_اسم_داتاسيت_فوزي_سيرتش": "names_dataset.nd_v3.NameDataset.fuzzy_search",
    "ناميس_داتاسيت_ند_ف_3_اسم_غلاف": "names_dataset.nd_v3.NameWrapper",
    "ناميس_داتاسيت_يميلس_تري_إلى_قسّم_ويث_تو_آخر_ناميس": "names_dataset.emails.try_to_split_with_two_last_names",
    "ناميس_داتاسيت_يميلس_يكستراكت_ناميس_فروم_يميل": "names_dataset.emails.extract_names_from_email",
}

NAMES_DATASET_CONSTS = {
}

IMPORT_MODULES = ['names_dataset', 'names_dataset.emails', 'names_dataset.nd_v3']
IMPORT_CHECK = r"(?<![\w.])(?:names_dataset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NAMES_DATASET_HELP = [
    "# names_dataset - مكتبة names_dataset للغة APL",
]

_NAMES_DATASET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _names_dataset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NAMES_DATASET_CONSTS:
        return NAMES_DATASET_CONSTS[word]
    if word in NAMES_DATASET_FUNCS:
        return NAMES_DATASET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NAMES_DATASET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NAMES_DATASET_TOKEN.sub(_names_dataset_replace, text)
