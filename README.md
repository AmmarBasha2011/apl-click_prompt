# مكتبة click_prompt للغة APL

مكتبة click_prompt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `click_prompt`.

## التثبيت

```
عمار مكتبة تحميل click_prompt
```

أو من داخل مشروعك:

```apl
استورد click_prompt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `click_prompt`، فلازم تكون متسطبة:

```
pip install click-prompt
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 36، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كليك_برومبت_ديكوراتورس_ارجومينت_اوتو_كومبليت_ارجومينت` | `click_prompt.decorators.argument.auto_complete_argument` | دالة |
| `كليك_برومبت_ديكوراتورس_ارجومينت_تشويك_ارجومينت` | `click_prompt.decorators.argument.choice_argument` | دالة |
| `كليك_برومبت_ديكوراتورس_ارجومينت_فيليباث_ارجومينت` | `click_prompt.decorators.argument.filepath_argument` | دالة |
| `كليك_برومبت_ديكوراتورس_ارجومينت_كونفيرم_ارجومينت` | `click_prompt.decorators.argument.confirm_argument` | دالة |
| `كليك_برومبت_ديكوراتورس_ارجومينت_ينبوت_نص_ارجومينت` | `click_prompt.decorators.argument.input_text_argument` | دالة |
| `كليك_برومبت_ديكوراتورس_خيار_اوتو_كومبليت_خيار` | `click_prompt.decorators.option.auto_complete_option` | دالة |
| `كليك_برومبت_ديكوراتورس_خيار_تشويك_خيار` | `click_prompt.decorators.option.choice_option` | دالة |
| `كليك_برومبت_ديكوراتورس_خيار_فيليباث_خيار` | `click_prompt.decorators.option.filepath_option` | دالة |
| `كليك_برومبت_ديكوراتورس_خيار_كونفيرم_خيار` | `click_prompt.decorators.option.confirm_option` | دالة |
| `كليك_برومبت_ديكوراتورس_خيار_ينبوت_نص_خيار` | `click_prompt.decorators.option.input_text_option` | دالة |
| `كليك_برومبت_كور_ارجومينت_اوتو_كومبليت_ارجومينت` | `click_prompt.core.argument.AutoCompleteArgument` | دالة |
| `كليك_برومبت_كور_ارجومينت_برومبت_ارجومينت` | `click_prompt.core.argument.PromptArgument` | دالة |
| `كليك_برومبت_كور_ارجومينت_برومبت_ارجومينت_استهلك_قيمة` | `click_prompt.core.argument.PromptArgument.consume_value` | دالة |
| `كليك_برومبت_كور_ارجومينت_تشويك_ارجومينت` | `click_prompt.core.argument.ChoiceArgument` | دالة |
| `كليك_برومبت_كور_ارجومينت_كونفيرم_ارجومينت` | `click_prompt.core.argument.ConfirmArgument` | دالة |
| `كليك_برومبت_كور_ارجومينت_ملف_مسار_ارجومينت` | `click_prompt.core.argument.FilePathArgument` | دالة |
| `كليك_برومبت_كور_ارجومينت_ينبوت_نص_ارجومينت` | `click_prompt.core.argument.InputTextArgument` | دالة |
| `كليك_برومبت_كور_باراميتير_اوتو_كومبليت_باراميتير` | `click_prompt.core.parameter.AutoCompleteParameter` | دالة |
| `كليك_برومبت_كور_باراميتير_اوتو_كومبليت_باراميتير_برومبت_فور_قيمة` | `click_prompt.core.parameter.AutoCompleteParameter.prompt_for_value` | دالة |
| `كليك_برومبت_كور_باراميتير_برومبت_باراميتير` | `click_prompt.core.parameter.PromptParameter` | دالة |
| `كليك_برومبت_كور_باراميتير_برومبت_باراميتير_برومبت_فور_قيمة` | `click_prompt.core.parameter.PromptParameter.prompt_for_value` | دالة |
| `كليك_برومبت_كور_باراميتير_برومبت_باراميتير_جلب_افتراضي_برومبت_قيمة` | `click_prompt.core.parameter.PromptParameter.get_default_prompt_value` | دالة |
| `كليك_برومبت_كور_باراميتير_تشويك_باراميتير` | `click_prompt.core.parameter.ChoiceParameter` | دالة |
| `كليك_برومبت_كور_باراميتير_تشويك_باراميتير_برومبت_فور_قيمة` | `click_prompt.core.parameter.ChoiceParameter.prompt_for_value` | دالة |
| `كليك_برومبت_كور_باراميتير_تشويك_باراميتير_بريبار_تشويك_قائمة` | `click_prompt.core.parameter.ChoiceParameter.prepare_choice_list` | دالة |
| `كليك_برومبت_كور_باراميتير_كونفيرم_باراميتير` | `click_prompt.core.parameter.ConfirmParameter` | دالة |
| `كليك_برومبت_كور_باراميتير_كونفيرم_باراميتير_برومبت_فور_قيمة` | `click_prompt.core.parameter.ConfirmParameter.prompt_for_value` | دالة |
| `كليك_برومبت_كور_باراميتير_ملف_مسار_باراميتير` | `click_prompt.core.parameter.FilePathParameter` | دالة |
| `كليك_برومبت_كور_باراميتير_ملف_مسار_باراميتير_برومبت_فور_قيمة` | `click_prompt.core.parameter.FilePathParameter.prompt_for_value` | دالة |
| `كليك_برومبت_كور_باراميتير_ينبوت_نص_باراميتير` | `click_prompt.core.parameter.InputTextParameter` | دالة |
| `كليك_برومبت_كور_باراميتير_ينبوت_نص_باراميتير_برومبت_فور_قيمة` | `click_prompt.core.parameter.InputTextParameter.prompt_for_value` | دالة |
| `كليك_برومبت_كور_خيار_اوتو_كومبليت_خيار` | `click_prompt.core.option.AutoCompleteOption` | دالة |
| `كليك_برومبت_كور_خيار_تشويك_خيار` | `click_prompt.core.option.ChoiceOption` | دالة |
| `كليك_برومبت_كور_خيار_كونفيرم_خيار` | `click_prompt.core.option.ConfirmOption` | دالة |
| `كليك_برومبت_كور_خيار_ملف_مسار_خيار` | `click_prompt.core.option.FilePathOption` | دالة |
| `كليك_برومبت_كور_خيار_ينبوت_نص_خيار` | `click_prompt.core.option.InputTextOption` | دالة |
