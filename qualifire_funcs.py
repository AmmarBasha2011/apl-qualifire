"""مولّد تلقائياً — مكتبة qualifire لـ APL.

مكتبة qualifire للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qualifire، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUALIFIRE_FUNCS = {
    "كواليفير_أنواع_LLM_تول_استدعاء": "qualifire.types.LLMToolCall",
    "كواليفير_أنواع_LLM_تول_ديفينيتيون": "qualifire.types.LLMToolDefinition",
    "كواليفير_أنواع_LLM_ميساج": "qualifire.types.LLMMessage",
    "كواليفير_أنواع_بوليسي_تارجيت": "qualifire.types.PolicyTarget",
    "كواليفير_أنواع_تول_ريسبونس": "qualifire.types.ToolResponse",
    "كواليفير_أنواع_سينتاكس_تشيك_ارجس": "qualifire.types.SyntaxCheckArgs",
    "كواليفير_أنواع_كومبيل_برومبت_ريسبونس": "qualifire.types.CompilePromptResponse",
    "كواليفير_أنواع_موديل_نمط": "qualifire.types.ModelMode",
    "كواليفير_أنواع_يفالواتيون_ريسبونس": "qualifire.types.EvaluationResponse",
    "كواليفير_أنواع_يفالواتيون_ريكويست": "qualifire.types.EvaluationRequest",
    "كواليفير_أنواع_يفالواتيون_ريكويست_فاليدات_موديل": "qualifire.types.EvaluationRequest.validate_model",
    "كواليفير_أنواع_يفالواتيون_نتيجة": "qualifire.types.EvaluationResult",
    "كواليفير_أنواع_يفالواتيون_نتيجة_عنصر": "qualifire.types.EvaluationResultItem",
    "كواليفير_أنواع_يفالواتيون_ينفوك_ريكويست": "qualifire.types.EvaluationInvokeRequest",
    "كواليفير_أنواع_يفالواتيون_ينفوك_ريكويست_فاليدات_موديل": "qualifire.types.EvaluationInvokeRequest.validate_model",
    "كواليفير_تراسير_ينيت_ينيت": "qualifire.tracer_init.init",
    "كواليفير_جلب_فيرسيون": "qualifire.get_version",
    "كواليفير_كلينت_كلينت": "qualifire.client.Client",
    "كواليفير_كلينت_كلينت_كومبيل_برومبت": "qualifire.client.Client.compile_prompt",
    "كواليفير_كلينت_كلينت_يفالوات": "qualifire.client.Client.evaluate",
    "كواليفير_كلينت_كلينت_ينفوك_يفالواتيون": "qualifire.client.Client.invoke_evaluation",
    "كواليفير_وتيلس_جلب_أساس_ورل": "qualifire.utils.get_base_url",
    "كواليفير_وتيلس_جلب_ابي_مفتاح": "qualifire.utils.get_api_key",
    "كواليفير_وتيلس_جلب_تراسينج_ورل": "qualifire.utils.get_tracing_url",
}

QUALIFIRE_CONSTS = {
    "كواليفير_أنواع_بوليسي_تارجيت_BOTH": "qualifire.types.PolicyTarget.BOTH",
    "كواليفير_أنواع_بوليسي_تارجيت_INPUT": "qualifire.types.PolicyTarget.INPUT",
    "كواليفير_أنواع_بوليسي_تارجيت_اوتبوت": "qualifire.types.PolicyTarget.OUTPUT",
    "كواليفير_أنواع_موديل_نمط_SPEED": "qualifire.types.ModelMode.SPEED",
    "كواليفير_أنواع_موديل_نمط_بالانسيد": "qualifire.types.ModelMode.BALANCED",
    "كواليفير_أنواع_موديل_نمط_كواليتي": "qualifire.types.ModelMode.QUALITY",
    "كواليفير_كونستس_كواليفير_API_KEY_ENV_VAR": "qualifire.consts.QUALIFIRE_API_KEY_ENV_VAR",
    "كواليفير_كونستس_كواليفير_BASE_URL_ENV_VAR": "qualifire.consts.QUALIFIRE_BASE_URL_ENV_VAR",
    "كواليفير_كونستس_كواليفير_تراسينج_URL_ENV_VAR": "qualifire.consts.QUALIFIRE_TRACING_URL_ENV_VAR",
    "كواليفير_وتيلس_كواليفير_API_KEY_ENV_VAR": "qualifire.utils.QUALIFIRE_API_KEY_ENV_VAR",
    "كواليفير_وتيلس_كواليفير_BASE_URL_ENV_VAR": "qualifire.utils.QUALIFIRE_BASE_URL_ENV_VAR",
    "كواليفير_وتيلس_كواليفير_تراسينج_URL_ENV_VAR": "qualifire.utils.QUALIFIRE_TRACING_URL_ENV_VAR",
}

IMPORT_MODULES = ['qualifire', 'qualifire.client', 'qualifire.consts', 'qualifire.tracer_init', 'qualifire.types', 'qualifire.utils']
IMPORT_CHECK = r"(?<![\w.])(?:qualifire)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUALIFIRE_HELP = [
    "# qualifire - مكتبة qualifire للغة APL",
]

_QUALIFIRE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qualifire_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUALIFIRE_CONSTS:
        return QUALIFIRE_CONSTS[word]
    if word in QUALIFIRE_FUNCS:
        return QUALIFIRE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUALIFIRE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUALIFIRE_TOKEN.sub(_qualifire_replace, text)
