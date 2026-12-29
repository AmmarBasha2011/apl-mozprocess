Last updated: 2026-12-06

# مكتبة mozprocess للغة APL

مكتبة mozprocess للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mozprocess`.

## التثبيت

```
عمار مكتبة تحميل mozprocess
```

أو من داخل مشروعك:

```apl
استورد mozprocess
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mozprocess`، فلازم تكون متسطبة:

```
pip install mozprocess
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موزبروسيس_بروسيسشاندلير_بروسيس_ريدير` | `mozprocess.processhandler.ProcessReader` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_اربط` | `mozprocess.processhandler.ProcessReader.join` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_بدء` | `mozprocess.processhandler.ProcessReader.start` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_ديبوج` | `mozprocess.processhandler.ProcessReader.debug` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_هل_اليف` | `mozprocess.processhandler.ProcessReader.is_alive` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_هل_ستيل_ريدينج` | `mozprocess.processhandler.ProcessReader.is_still_reading` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير` | `mozprocess.processhandler.ProcessHandler` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين` | `mozprocess.processhandler.ProcessHandlerMixin` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_انتظار` | `mozprocess.processhandler.ProcessHandlerMixin.wait` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_بروسيس_اوتبوت` | `mozprocess.processhandler.ProcessHandlerMixin.processOutput` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_بول` | `mozprocess.processhandler.ProcessHandlerMixin.poll` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_بيد_يكسيستس` | `mozprocess.processhandler.ProcessHandlerMixin.pid_exists` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_تشيك_فور_ديتاتشيد` | `mozprocess.processhandler.ProcessHandlerMixin.check_for_detached` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_ديبوج` | `mozprocess.processhandler.ProcessHandlerMixin.debug` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_شغّل` | `mozprocess.processhandler.ProcessHandlerMixin.run` | دالة |
| `موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_كيل` | `mozprocess.processhandler.ProcessHandlerMixin.kill` | دالة |
| `موزبروسيس_بروسيسشاندلير_تدفق_اوتبوت` | `mozprocess.processhandler.StreamOutput` | دالة |
| `موزبروسيس_بروسيسشاندلير_ستور_اوتبوت` | `mozprocess.processhandler.StoreOutput` | دالة |
| `موزبروسيس_بروسيسشاندلير_سجل_اوتبوت` | `mozprocess.processhandler.LogOutput` | دالة |
| `موزبروسيس_بروسيسشاندلير_كالابل_قائمة` | `mozprocess.processhandler.CallableList` | دالة |
| `موزبروسيس_تيرميناتيون_تيرميناتيون_ريكويستيد` | `mozprocess.termination.TerminationRequested` | دالة |
| `موزبروسيس_تيرميناتيون_هاندل_تيرميناتيون` | `mozprocess.termination.handle_termination` | دالة |
| `موزبروسيس_موزبروسيس_شغّل_اند_انتظار` | `mozprocess.mozprocess.run_and_wait` | دالة |
| `موزبروسيس_بروسيسشاندلير_ينتيرفال_بروسيس_ALIVE_CHECK` | `mozprocess.processhandler.INTERVAL_PROCESS_ALIVE_CHECK` | ثابت |
| `موزبروسيس_ينتيرفال_بروسيس_ALIVE_CHECK` | `mozprocess.INTERVAL_PROCESS_ALIVE_CHECK` | ثابت |
