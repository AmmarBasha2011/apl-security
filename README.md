# مكتبة security للغة APL

مكتبة security للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `security`.

## التثبيت

```
عمار مكتبة تحميل security
```

أو من داخل مشروعك:

```apl
استورد security
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `security`، فلازم تكون متسطبة:

```
pip install security
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 16، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيكوريتي_ساف_ريكويستس_ابي_بوست` | `security.safe_requests.api.post` | دالة |
| `سيكوريتي_ساف_ريكويستس_ابي_جلب` | `security.safe_requests.api.get` | دالة |
| `سيكوريتي_ساف_ريكويستس_ابي_ورل_بارسير` | `security.safe_requests.api.UrlParser` | دالة |
| `سيكوريتي_ساف_ريكويستس_ابي_ورل_بارسير_تشيك` | `security.safe_requests.api.UrlParser.check` | دالة |
| `سيكوريتي_ساف_ريكويستس_ابي_ورلوبين` | `security.safe_requests.api.urlopen` | دالة |
| `سيكوريتي_ساف_ريكويستس_هوست_فاليداتورس_أساس_هوست_فاليداتور` | `security.safe_requests.host_validators.BaseHostValidator` | دالة |
| `سيكوريتي_ساف_ريكويستس_هوست_فاليداتورس_افتراضي_هوست_فاليداتور` | `security.safe_requests.host_validators.DefaultHostValidator` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_تشيك` | `security.safe_command.api.check` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_تشيك_بانيد_يكسيكوتابل` | `security.safe_command.api.check_banned_executable` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_تشيك_سينسيتيف_فيليس` | `security.safe_command.api.check_sensitive_files` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_تشيك_مسار_نوع` | `security.safe_command.api.check_path_type` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_تشيك_ملف_جمّع` | `security.safe_command.api.check_file_group` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_تشيك_ملف_ونير` | `security.safe_command.api.check_file_owner` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_تشيك_مولتيبل_كوماندس` | `security.safe_command.api.check_multiple_commands` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_شغّل` | `security.safe_command.api.run` | دالة |
| `سيكوريتي_يكسيبتيونس_سيكوريتي_استثناء` | `security.exceptions.SecurityException` | دالة |
| `سيكوريتي_ساف_كوماند_ابي_X_OK` | `security.safe_command.api.X_OK` | ثابت |
