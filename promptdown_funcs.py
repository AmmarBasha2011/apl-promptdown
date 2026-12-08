"""مولّد تلقائياً — مكتبة promptdown لـ APL.

مكتبة promptdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية promptdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROMPTDOWN_FUNCS = {
    "برومبتدون_أنواع_تشات_كومبليتيون_كونتينت_جزء": "promptdown.types.ChatCompletionContentPart",
    "برومبتدون_أنواع_تشات_كومبليتيون_ميساج": "promptdown.types.ChatCompletionMessage",
    "برومبتدون_أنواع_ريسبونسيس_جزء": "promptdown.types.ResponsesPart",
    "برومبتدون_أنواع_ريسبونسيس_ميساج": "promptdown.types.ResponsesMessage",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت": "promptdown.promptdown.StructuredPrompt",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_برومبتدون_ملف": "promptdown.promptdown.StructuredPrompt.to_promptdown_file",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_برومبتدون_نص": "promptdown.promptdown.StructuredPrompt.to_promptdown_string",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_تشات_كومبليتيون_ميساجيس": "promptdown.promptdown.StructuredPrompt.to_chat_completion_messages",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_ريسبونسيس_ينبوت": "promptdown.promptdown.StructuredPrompt.to_responses_input",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_ابلي_تيمبلات_قيم": "promptdown.promptdown.StructuredPrompt.apply_template_values",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_فروم_باكاج_ريساورك": "promptdown.promptdown.StructuredPrompt.from_package_resource",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_فروم_برومبتدون_ملف": "promptdown.promptdown.StructuredPrompt.from_promptdown_file",
    "برومبتدون_برومبتدون_ستروكتوريد_برومبت_فروم_برومبتدون_نص": "promptdown.promptdown.StructuredPrompt.from_promptdown_string",
    "برومبتدون_برومبتدون_ميساج": "promptdown.promptdown.Message",
    "برومبتدون_كونفيرتيرس_كونفيرت_تشات_ميساجيس_إلى_ريسبونسيس_ينبوت": "promptdown.converters.convert_chat_messages_to_responses_input",
    "برومبتدون_كونفيرتيرس_كويرك_إلى_ريسبونس_أجزاء": "promptdown.converters.coerce_to_response_parts",
}

PROMPTDOWN_CONSTS = {
}

IMPORT_MODULES = ['promptdown', 'promptdown.converters', 'promptdown.promptdown', 'promptdown.types']
IMPORT_CHECK = r"(?<![\w.])(?:promptdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROMPTDOWN_HELP = [
    "# promptdown - مكتبة promptdown للغة APL",
]

_PROMPTDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _promptdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROMPTDOWN_CONSTS:
        return PROMPTDOWN_CONSTS[word]
    if word in PROMPTDOWN_FUNCS:
        return PROMPTDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROMPTDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROMPTDOWN_TOKEN.sub(_promptdown_replace, text)
