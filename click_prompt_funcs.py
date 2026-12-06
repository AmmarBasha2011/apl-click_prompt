"""مولّد تلقائياً — مكتبة click_prompt لـ APL.

مكتبة click_prompt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية click_prompt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLICK_PROMPT_FUNCS = {
    "كليك_برومبت_ديكوراتورس_ارجومينت_اوتو_كومبليت_ارجومينت": "click_prompt.decorators.argument.auto_complete_argument",
    "كليك_برومبت_ديكوراتورس_ارجومينت_تشويك_ارجومينت": "click_prompt.decorators.argument.choice_argument",
    "كليك_برومبت_ديكوراتورس_ارجومينت_فيليباث_ارجومينت": "click_prompt.decorators.argument.filepath_argument",
    "كليك_برومبت_ديكوراتورس_ارجومينت_كونفيرم_ارجومينت": "click_prompt.decorators.argument.confirm_argument",
    "كليك_برومبت_ديكوراتورس_ارجومينت_ينبوت_نص_ارجومينت": "click_prompt.decorators.argument.input_text_argument",
    "كليك_برومبت_ديكوراتورس_خيار_اوتو_كومبليت_خيار": "click_prompt.decorators.option.auto_complete_option",
    "كليك_برومبت_ديكوراتورس_خيار_تشويك_خيار": "click_prompt.decorators.option.choice_option",
    "كليك_برومبت_ديكوراتورس_خيار_فيليباث_خيار": "click_prompt.decorators.option.filepath_option",
    "كليك_برومبت_ديكوراتورس_خيار_كونفيرم_خيار": "click_prompt.decorators.option.confirm_option",
    "كليك_برومبت_ديكوراتورس_خيار_ينبوت_نص_خيار": "click_prompt.decorators.option.input_text_option",
    "كليك_برومبت_كور_ارجومينت_اوتو_كومبليت_ارجومينت": "click_prompt.core.argument.AutoCompleteArgument",
    "كليك_برومبت_كور_ارجومينت_برومبت_ارجومينت": "click_prompt.core.argument.PromptArgument",
    "كليك_برومبت_كور_ارجومينت_برومبت_ارجومينت_استهلك_قيمة": "click_prompt.core.argument.PromptArgument.consume_value",
    "كليك_برومبت_كور_ارجومينت_تشويك_ارجومينت": "click_prompt.core.argument.ChoiceArgument",
    "كليك_برومبت_كور_ارجومينت_كونفيرم_ارجومينت": "click_prompt.core.argument.ConfirmArgument",
    "كليك_برومبت_كور_ارجومينت_ملف_مسار_ارجومينت": "click_prompt.core.argument.FilePathArgument",
    "كليك_برومبت_كور_ارجومينت_ينبوت_نص_ارجومينت": "click_prompt.core.argument.InputTextArgument",
    "كليك_برومبت_كور_باراميتير_اوتو_كومبليت_باراميتير": "click_prompt.core.parameter.AutoCompleteParameter",
    "كليك_برومبت_كور_باراميتير_اوتو_كومبليت_باراميتير_برومبت_فور_قيمة": "click_prompt.core.parameter.AutoCompleteParameter.prompt_for_value",
    "كليك_برومبت_كور_باراميتير_برومبت_باراميتير": "click_prompt.core.parameter.PromptParameter",
    "كليك_برومبت_كور_باراميتير_برومبت_باراميتير_برومبت_فور_قيمة": "click_prompt.core.parameter.PromptParameter.prompt_for_value",
    "كليك_برومبت_كور_باراميتير_برومبت_باراميتير_جلب_افتراضي_برومبت_قيمة": "click_prompt.core.parameter.PromptParameter.get_default_prompt_value",
    "كليك_برومبت_كور_باراميتير_تشويك_باراميتير": "click_prompt.core.parameter.ChoiceParameter",
    "كليك_برومبت_كور_باراميتير_تشويك_باراميتير_برومبت_فور_قيمة": "click_prompt.core.parameter.ChoiceParameter.prompt_for_value",
    "كليك_برومبت_كور_باراميتير_تشويك_باراميتير_بريبار_تشويك_قائمة": "click_prompt.core.parameter.ChoiceParameter.prepare_choice_list",
    "كليك_برومبت_كور_باراميتير_كونفيرم_باراميتير": "click_prompt.core.parameter.ConfirmParameter",
    "كليك_برومبت_كور_باراميتير_كونفيرم_باراميتير_برومبت_فور_قيمة": "click_prompt.core.parameter.ConfirmParameter.prompt_for_value",
    "كليك_برومبت_كور_باراميتير_ملف_مسار_باراميتير": "click_prompt.core.parameter.FilePathParameter",
    "كليك_برومبت_كور_باراميتير_ملف_مسار_باراميتير_برومبت_فور_قيمة": "click_prompt.core.parameter.FilePathParameter.prompt_for_value",
    "كليك_برومبت_كور_باراميتير_ينبوت_نص_باراميتير": "click_prompt.core.parameter.InputTextParameter",
    "كليك_برومبت_كور_باراميتير_ينبوت_نص_باراميتير_برومبت_فور_قيمة": "click_prompt.core.parameter.InputTextParameter.prompt_for_value",
    "كليك_برومبت_كور_خيار_اوتو_كومبليت_خيار": "click_prompt.core.option.AutoCompleteOption",
    "كليك_برومبت_كور_خيار_تشويك_خيار": "click_prompt.core.option.ChoiceOption",
    "كليك_برومبت_كور_خيار_كونفيرم_خيار": "click_prompt.core.option.ConfirmOption",
    "كليك_برومبت_كور_خيار_ملف_مسار_خيار": "click_prompt.core.option.FilePathOption",
    "كليك_برومبت_كور_خيار_ينبوت_نص_خيار": "click_prompt.core.option.InputTextOption",
}

CLICK_PROMPT_CONSTS = {
}

IMPORT_MODULES = ['click_prompt', 'click_prompt.core.argument', 'click_prompt.core.option', 'click_prompt.core.parameter', 'click_prompt.decorators.argument', 'click_prompt.decorators.option']
IMPORT_CHECK = r"(?<![\w.])(?:click_prompt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLICK_PROMPT_HELP = [
    "# click_prompt - مكتبة click_prompt للغة APL",
]

_CLICK_PROMPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _click_prompt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLICK_PROMPT_CONSTS:
        return CLICK_PROMPT_CONSTS[word]
    if word in CLICK_PROMPT_FUNCS:
        return CLICK_PROMPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLICK_PROMPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLICK_PROMPT_TOKEN.sub(_click_prompt_replace, text)
