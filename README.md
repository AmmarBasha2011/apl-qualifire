Last updated: 2026-12-08

# مكتبة qualifire للغة APL

مكتبة qualifire للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `qualifire`.

## التثبيت

```
عمار مكتبة تحميل qualifire
```

أو من داخل مشروعك:

```apl
استورد qualifire
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `qualifire`، فلازم تكون متسطبة:

```
pip install qualifire
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 24، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كواليفير_أنواع_LLM_تول_استدعاء` | `qualifire.types.LLMToolCall` | دالة |
| `كواليفير_أنواع_LLM_تول_ديفينيتيون` | `qualifire.types.LLMToolDefinition` | دالة |
| `كواليفير_أنواع_LLM_ميساج` | `qualifire.types.LLMMessage` | دالة |
| `كواليفير_أنواع_بوليسي_تارجيت` | `qualifire.types.PolicyTarget` | دالة |
| `كواليفير_أنواع_تول_ريسبونس` | `qualifire.types.ToolResponse` | دالة |
| `كواليفير_أنواع_سينتاكس_تشيك_ارجس` | `qualifire.types.SyntaxCheckArgs` | دالة |
| `كواليفير_أنواع_كومبيل_برومبت_ريسبونس` | `qualifire.types.CompilePromptResponse` | دالة |
| `كواليفير_أنواع_موديل_نمط` | `qualifire.types.ModelMode` | دالة |
| `كواليفير_أنواع_يفالواتيون_ريسبونس` | `qualifire.types.EvaluationResponse` | دالة |
| `كواليفير_أنواع_يفالواتيون_ريكويست` | `qualifire.types.EvaluationRequest` | دالة |
| `كواليفير_أنواع_يفالواتيون_ريكويست_فاليدات_موديل` | `qualifire.types.EvaluationRequest.validate_model` | دالة |
| `كواليفير_أنواع_يفالواتيون_نتيجة` | `qualifire.types.EvaluationResult` | دالة |
| `كواليفير_أنواع_يفالواتيون_نتيجة_عنصر` | `qualifire.types.EvaluationResultItem` | دالة |
| `كواليفير_أنواع_يفالواتيون_ينفوك_ريكويست` | `qualifire.types.EvaluationInvokeRequest` | دالة |
| `كواليفير_أنواع_يفالواتيون_ينفوك_ريكويست_فاليدات_موديل` | `qualifire.types.EvaluationInvokeRequest.validate_model` | دالة |
| `كواليفير_تراسير_ينيت_ينيت` | `qualifire.tracer_init.init` | دالة |
| `كواليفير_جلب_فيرسيون` | `qualifire.get_version` | دالة |
| `كواليفير_كلينت_كلينت` | `qualifire.client.Client` | دالة |
| `كواليفير_كلينت_كلينت_كومبيل_برومبت` | `qualifire.client.Client.compile_prompt` | دالة |
| `كواليفير_كلينت_كلينت_يفالوات` | `qualifire.client.Client.evaluate` | دالة |
| `كواليفير_كلينت_كلينت_ينفوك_يفالواتيون` | `qualifire.client.Client.invoke_evaluation` | دالة |
| `كواليفير_وتيلس_جلب_أساس_ورل` | `qualifire.utils.get_base_url` | دالة |
| `كواليفير_وتيلس_جلب_ابي_مفتاح` | `qualifire.utils.get_api_key` | دالة |
| `كواليفير_وتيلس_جلب_تراسينج_ورل` | `qualifire.utils.get_tracing_url` | دالة |
| `كواليفير_أنواع_بوليسي_تارجيت_BOTH` | `qualifire.types.PolicyTarget.BOTH` | ثابت |
| `كواليفير_أنواع_بوليسي_تارجيت_INPUT` | `qualifire.types.PolicyTarget.INPUT` | ثابت |
| `كواليفير_أنواع_بوليسي_تارجيت_اوتبوت` | `qualifire.types.PolicyTarget.OUTPUT` | ثابت |
| `كواليفير_أنواع_موديل_نمط_SPEED` | `qualifire.types.ModelMode.SPEED` | ثابت |
| `كواليفير_أنواع_موديل_نمط_بالانسيد` | `qualifire.types.ModelMode.BALANCED` | ثابت |
| `كواليفير_أنواع_موديل_نمط_كواليتي` | `qualifire.types.ModelMode.QUALITY` | ثابت |
| `كواليفير_كونستس_كواليفير_API_KEY_ENV_VAR` | `qualifire.consts.QUALIFIRE_API_KEY_ENV_VAR` | ثابت |
| `كواليفير_كونستس_كواليفير_BASE_URL_ENV_VAR` | `qualifire.consts.QUALIFIRE_BASE_URL_ENV_VAR` | ثابت |
| `كواليفير_كونستس_كواليفير_تراسينج_URL_ENV_VAR` | `qualifire.consts.QUALIFIRE_TRACING_URL_ENV_VAR` | ثابت |
| `كواليفير_وتيلس_كواليفير_API_KEY_ENV_VAR` | `qualifire.utils.QUALIFIRE_API_KEY_ENV_VAR` | ثابت |
| `كواليفير_وتيلس_كواليفير_BASE_URL_ENV_VAR` | `qualifire.utils.QUALIFIRE_BASE_URL_ENV_VAR` | ثابت |
| `كواليفير_وتيلس_كواليفير_تراسينج_URL_ENV_VAR` | `qualifire.utils.QUALIFIRE_TRACING_URL_ENV_VAR` | ثابت |
