"""مولّد تلقائياً — مكتبة convertorio_sdk لـ APL.

مكتبة convertorio_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية convertorio_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONVERTORIO_SDK_FUNCS = {
    "كونفيرتوريو_سدك_كلينت_كونفيرتوريو_كلينت": "convertorio_sdk.client.ConvertorioClient",
    "كونفيرتوريو_سدك_كلينت_كونفيرتوريو_كلينت_جلب_اكاونت": "convertorio_sdk.client.ConvertorioClient.get_account",
    "كونفيرتوريو_سدك_كلينت_كونفيرتوريو_كلينت_جلب_جوب": "convertorio_sdk.client.ConvertorioClient.get_job",
    "كونفيرتوريو_سدك_كلينت_كونفيرتوريو_كلينت_عند": "convertorio_sdk.client.ConvertorioClient.on",
    "كونفيرتوريو_سدك_كلينت_كونفيرتوريو_كلينت_قائمة_جوبس": "convertorio_sdk.client.ConvertorioClient.list_jobs",
    "كونفيرتوريو_سدك_كلينت_كونفيرتوريو_كلينت_كونفيرت_ملف": "convertorio_sdk.client.ConvertorioClient.convert_file",
    "كونفيرتوريو_سدك_كلينت_كونفيرسيون_خطأ": "convertorio_sdk.client.ConversionError",
}

CONVERTORIO_SDK_CONSTS = {
}

IMPORT_MODULES = ['convertorio_sdk', 'convertorio_sdk.client']
IMPORT_CHECK = r"(?<![\w.])(?:convertorio_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONVERTORIO_SDK_HELP = [
    "# convertorio_sdk - مكتبة convertorio_sdk للغة APL",
]

_CONVERTORIO_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _convertorio_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONVERTORIO_SDK_CONSTS:
        return CONVERTORIO_SDK_CONSTS[word]
    if word in CONVERTORIO_SDK_FUNCS:
        return CONVERTORIO_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONVERTORIO_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONVERTORIO_SDK_TOKEN.sub(_convertorio_sdk_replace, text)
