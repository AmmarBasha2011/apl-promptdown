Last updated: 2026-12-08

# مكتبة promptdown للغة APL

مكتبة promptdown للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `promptdown`.

## التثبيت

```
عمار مكتبة تحميل promptdown
```

أو من داخل مشروعك:

```apl
استورد promptdown
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `promptdown`، فلازم تكون متسطبة:

```
pip install promptdown
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `برومبتدون_أنواع_تشات_كومبليتيون_كونتينت_جزء` | `promptdown.types.ChatCompletionContentPart` | دالة |
| `برومبتدون_أنواع_تشات_كومبليتيون_ميساج` | `promptdown.types.ChatCompletionMessage` | دالة |
| `برومبتدون_أنواع_ريسبونسيس_جزء` | `promptdown.types.ResponsesPart` | دالة |
| `برومبتدون_أنواع_ريسبونسيس_ميساج` | `promptdown.types.ResponsesMessage` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت` | `promptdown.promptdown.StructuredPrompt` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_برومبتدون_ملف` | `promptdown.promptdown.StructuredPrompt.to_promptdown_file` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_برومبتدون_نص` | `promptdown.promptdown.StructuredPrompt.to_promptdown_string` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_تشات_كومبليتيون_ميساجيس` | `promptdown.promptdown.StructuredPrompt.to_chat_completion_messages` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_إلى_ريسبونسيس_ينبوت` | `promptdown.promptdown.StructuredPrompt.to_responses_input` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_ابلي_تيمبلات_قيم` | `promptdown.promptdown.StructuredPrompt.apply_template_values` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_فروم_باكاج_ريساورك` | `promptdown.promptdown.StructuredPrompt.from_package_resource` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_فروم_برومبتدون_ملف` | `promptdown.promptdown.StructuredPrompt.from_promptdown_file` | دالة |
| `برومبتدون_برومبتدون_ستروكتوريد_برومبت_فروم_برومبتدون_نص` | `promptdown.promptdown.StructuredPrompt.from_promptdown_string` | دالة |
| `برومبتدون_برومبتدون_ميساج` | `promptdown.promptdown.Message` | دالة |
| `برومبتدون_كونفيرتيرس_كونفيرت_تشات_ميساجيس_إلى_ريسبونسيس_ينبوت` | `promptdown.converters.convert_chat_messages_to_responses_input` | دالة |
| `برومبتدون_كونفيرتيرس_كويرك_إلى_ريسبونس_أجزاء` | `promptdown.converters.coerce_to_response_parts` | دالة |
