"""مولّد تلقائياً — مكتبة security لـ APL.

مكتبة security للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية security، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SECURITY_FUNCS = {
    "سيكوريتي_ساف_ريكويستس_ابي_بوست": "security.safe_requests.api.post",
    "سيكوريتي_ساف_ريكويستس_ابي_جلب": "security.safe_requests.api.get",
    "سيكوريتي_ساف_ريكويستس_ابي_ورل_بارسير": "security.safe_requests.api.UrlParser",
    "سيكوريتي_ساف_ريكويستس_ابي_ورل_بارسير_تشيك": "security.safe_requests.api.UrlParser.check",
    "سيكوريتي_ساف_ريكويستس_ابي_ورلوبين": "security.safe_requests.api.urlopen",
    "سيكوريتي_ساف_ريكويستس_هوست_فاليداتورس_أساس_هوست_فاليداتور": "security.safe_requests.host_validators.BaseHostValidator",
    "سيكوريتي_ساف_ريكويستس_هوست_فاليداتورس_افتراضي_هوست_فاليداتور": "security.safe_requests.host_validators.DefaultHostValidator",
    "سيكوريتي_ساف_كوماند_ابي_تشيك": "security.safe_command.api.check",
    "سيكوريتي_ساف_كوماند_ابي_تشيك_بانيد_يكسيكوتابل": "security.safe_command.api.check_banned_executable",
    "سيكوريتي_ساف_كوماند_ابي_تشيك_سينسيتيف_فيليس": "security.safe_command.api.check_sensitive_files",
    "سيكوريتي_ساف_كوماند_ابي_تشيك_مسار_نوع": "security.safe_command.api.check_path_type",
    "سيكوريتي_ساف_كوماند_ابي_تشيك_ملف_جمّع": "security.safe_command.api.check_file_group",
    "سيكوريتي_ساف_كوماند_ابي_تشيك_ملف_ونير": "security.safe_command.api.check_file_owner",
    "سيكوريتي_ساف_كوماند_ابي_تشيك_مولتيبل_كوماندس": "security.safe_command.api.check_multiple_commands",
    "سيكوريتي_ساف_كوماند_ابي_شغّل": "security.safe_command.api.run",
    "سيكوريتي_يكسيبتيونس_سيكوريتي_استثناء": "security.exceptions.SecurityException",
}

SECURITY_CONSTS = {
    "سيكوريتي_ساف_كوماند_ابي_X_OK": "security.safe_command.api.X_OK",
}

IMPORT_MODULES = ['security', 'security.exceptions', 'security.safe_command.api', 'security.safe_requests.api', 'security.safe_requests.host_validators']
IMPORT_CHECK = r"(?<![\w.])(?:security)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SECURITY_HELP = [
    "# security - مكتبة security للغة APL",
]

_SECURITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _security_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SECURITY_CONSTS:
        return SECURITY_CONSTS[word]
    if word in SECURITY_FUNCS:
        return SECURITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SECURITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SECURITY_TOKEN.sub(_security_replace, text)
