# مكتبة actions_python_core للغة APL

مكتبة actions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `actions`.

## التثبيت

```
عمار مكتبة تحميل actions_python_core
```

أو من داخل مشروعك:

```apl
استورد actions
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `actions`، فلازم تكون متسطبة:

```
pip install actions-python-core
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 40، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكتيونس_كور_كور_أضف_مسار` | `actions.core.core.add_path` | دالة |
| `اكتيونس_كور_كور_انوتاتيون_بروبيرتيس` | `actions.core.core.AnnotationProperties` | دالة |
| `اكتيونس_كور_كور_بدء_جمّع` | `actions.core.core.start_group` | دالة |
| `اكتيونس_كور_كور_جلب_بولين_ينبوت` | `actions.core.core.get_boolean_input` | دالة |
| `اكتيونس_كور_كور_جلب_حالة` | `actions.core.core.get_state` | دالة |
| `اكتيونس_كور_كور_جلب_مولتيلين_ينبوت` | `actions.core.core.get_multiline_input` | دالة |
| `اكتيونس_كور_كور_جلب_يد_توكين` | `actions.core.core.get_id_token` | دالة |
| `اكتيونس_كور_كور_جلب_ينبوت` | `actions.core.core.get_input` | دالة |
| `اكتيونس_كور_كور_جمّع` | `actions.core.core.group` | دالة |
| `اكتيونس_كور_كور_خطأ` | `actions.core.core.error` | دالة |
| `اكتيونس_كور_كور_ديبوج` | `actions.core.core.debug` | دالة |
| `اكتيونس_كور_كور_ساف_حالة` | `actions.core.core.save_state` | دالة |
| `اكتيونس_كور_كور_ضبط_اوتبوت` | `actions.core.core.set_output` | دالة |
| `اكتيونس_كور_كور_ضبط_سيكريت` | `actions.core.core.set_secret` | دالة |
| `اكتيونس_كور_كور_ضبط_فيليد` | `actions.core.core.set_failed` | دالة |
| `اكتيونس_كور_كور_ضبط_كوماند_يتشو` | `actions.core.core.set_command_echo` | دالة |
| `اكتيونس_كور_كور_معلومات` | `actions.core.core.info` | دالة |
| `اكتيونس_كور_كور_نهاية_جمّع` | `actions.core.core.end_group` | دالة |
| `اكتيونس_كور_كور_نوتيك` | `actions.core.core.notice` | دالة |
| `اكتيونس_كور_كور_هل_ديبوج` | `actions.core.core.is_debug` | دالة |
| `اكتيونس_كور_كور_وارنينج` | `actions.core.core.warning` | دالة |
| `اكتيونس_كور_كور_يكسبورت_فاريابل` | `actions.core.core.export_variable` | دالة |
| `اكتيونس_كور_كور_يكسيت_كود` | `actions.core.core.ExitCode` | دالة |
| `اكتيونس_كور_كور_ينبوت_خيارات` | `actions.core.core.InputOptions` | دالة |
| `اكتيونس_كور_كوماند_كوماند` | `actions.core.command.Command` | دالة |
| `اكتيونس_كور_كوماند_يسكاب_بروبيرتي` | `actions.core.command.escape_property` | دالة |
| `اكتيونس_كور_كوماند_يسكاب_بيانات` | `actions.core.command.escape_data` | دالة |
| `اكتيونس_كور_كوماند_يسوي` | `actions.core.command.issue` | دالة |
| `اكتيونس_كور_كوماند_يسوي_كوماند` | `actions.core.command.issue_command` | دالة |
| `اكتيونس_كور_مسار_وتيلس_إلى_بلاتفورم_مسار` | `actions.core.path_utils.to_platform_path` | دالة |
| `اكتيونس_كور_مسار_وتيلس_إلى_بوسيكس_مسار` | `actions.core.path_utils.to_posix_path` | دالة |
| `اكتيونس_كور_مسار_وتيلس_إلى_وين_32_مسار` | `actions.core.path_utils.to_win32_path` | دالة |
| `اكتيونس_كور_ملف_كوماند_بريبار_مفتاح_قيمة_ميساج` | `actions.core.file_command.prepare_key_value_message` | دالة |
| `اكتيونس_كور_ملف_كوماند_يسوي_ملف_كوماند` | `actions.core.file_command.issue_file_command` | دالة |
| `اكتيونس_كور_وتيلس_إلى_كوماند_بروبيرتيس` | `actions.core.utils.to_command_properties` | دالة |
| `اكتيونس_كور_وتيلس_إلى_كوماند_قيمة` | `actions.core.utils.to_command_value` | دالة |
| `اكتيونس_كور_ويدك_وتيلس_بيرير_اوث` | `actions.core.oidc_utils.BearerAuth` | دالة |
| `اكتيونس_كور_ويدك_وتيلس_بيرير_اوث_اوث_فلو` | `actions.core.oidc_utils.BearerAuth.auth_flow` | دالة |
| `اكتيونس_كور_ويدك_وتيلس_ويدك_كلينت` | `actions.core.oidc_utils.OidcClient` | دالة |
| `اكتيونس_كور_ويدك_وتيلس_ويدك_كلينت_جلب_يد_توكين` | `actions.core.oidc_utils.OidcClient.get_id_token` | دالة |
| `اكتيونس_كور_كور_يكسيت_كود_سوكسيس` | `actions.core.core.ExitCode.SUCCESS` | ثابت |
| `اكتيونس_كور_كور_يكسيت_كود_فيلور` | `actions.core.core.ExitCode.FAILURE` | ثابت |
| `اكتيونس_كور_كوماند_CMD_نص` | `actions.core.command.CMD_STRING` | ثابت |
