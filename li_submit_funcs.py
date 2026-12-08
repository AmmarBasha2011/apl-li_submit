"""مولّد تلقائياً — مكتبة li_submit لـ APL.

مكتبة li_submit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية li_submit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LI_SUBMIT_FUNCS = {
    "لي_سوبميت_لي_سوبميت_ريجيستراتيون_ريسبونس": "li_submit.li_submit.RegistrationResponse",
    "لي_سوبميت_لي_سوبميت_ريجيستراتيون_نتيجة": "li_submit.li_submit.RegistrationResult",
    "لي_سوبميت_لي_سوبميت_ريجيستير_سيت": "li_submit.li_submit.register_site",
    "لي_سوبميت_لي_سوبميت_ليف_ينتيرنيت_ريجيستراتيون": "li_submit.li_submit.LiveInternetRegistration",
    "لي_سوبميت_لي_سوبميت_ليف_ينتيرنيت_ريجيستراتيون_ريجيستير_سيت": "li_submit.li_submit.LiveInternetRegistration.register_site",
    "لي_سوبميت_يكسيبتيونس_انتي_كابتشا_خطأ": "li_submit.exceptions.AntiCaptchaError",
    "لي_سوبميت_يكسيبتيونس_ريجيستراتيون_خطأ": "li_submit.exceptions.RegistrationError",
    "لي_سوبميت_يكسيبتيونس_كابتشا_خطأ": "li_submit.exceptions.CaptchaError",
    "لي_سوبميت_يكسيبتيونس_ليف_ينتيرنيت_خطأ": "li_submit.exceptions.LiveInternetError",
}

LI_SUBMIT_CONSTS = {
}

IMPORT_MODULES = ['li_submit', 'li_submit.exceptions', 'li_submit.li_submit']
IMPORT_CHECK = r"(?<![\w.])(?:li_submit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LI_SUBMIT_HELP = [
    "# li_submit - مكتبة li_submit للغة APL",
]

_LI_SUBMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _li_submit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LI_SUBMIT_CONSTS:
        return LI_SUBMIT_CONSTS[word]
    if word in LI_SUBMIT_FUNCS:
        return LI_SUBMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LI_SUBMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LI_SUBMIT_TOKEN.sub(_li_submit_replace, text)
