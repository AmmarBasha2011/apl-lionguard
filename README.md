# مكتبة lionguard للغة APL

مكتبة lionguard للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lionguard`.

## التثبيت

```
عمار مكتبة تحميل lionguard
```

أو من داخل مشروعك:

```apl
استورد lionguard
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lionguard`، فلازم تكون متسطبة:

```
pip install lionguard
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 83، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليونجوارد_دين_اب_تشيك_ليسينس` | `lionguard.den.app.check_license` | دالة |
| `ليونجوارد_دين_اب_حمّل_إعداد` | `lionguard.den.app.load_config` | دالة |
| `ليونجوارد_دين_اب_دين_اب` | `lionguard.den.app.DenApp` | دالة |
| `ليونجوارد_دين_اب_دين_اب_شغّل` | `lionguard.den.app.DenApp.run` | دالة |
| `ليونجوارد_دين_اب_ساف_إعداد` | `lionguard.den.app.save_config` | دالة |
| `ليونجوارد_دين_اب_فعّل_ليسينس` | `lionguard.den.app.activate_license` | دالة |
| `ليونجوارد_دين_اب_فيتش_بوبا_درافتس` | `lionguard.den.app.fetch_bubba_drafts` | دالة |
| `ليونجوارد_دين_اب_فيتش_فليت_ستاتوس` | `lionguard.den.app.fetch_fleet_status` | دالة |
| `ليونجوارد_دين_اب_مين` | `lionguard.den.app.main` | دالة |
| `ليونجوارد_كلي_مين_مين` | `lionguard.cli.main.main` | دالة |
| `ليونجوارد_كور_اوديت_سجل_اوديت_لوجير` | `lionguard.core.audit_log.AuditLogger` | دالة |
| `ليونجوارد_كور_اوديت_سجل_اوديت_لوجير_جلب_إحصاءات` | `lionguard.core.audit_log.AuditLogger.get_stats` | دالة |
| `ليونجوارد_كور_اوديت_سجل_اوديت_لوجير_جلب_ريسينت` | `lionguard.core.audit_log.AuditLogger.get_recent` | دالة |
| `ليونجوارد_كور_اوديت_سجل_اوديت_لوجير_سجل` | `lionguard.core.audit_log.AuditLogger.log` | دالة |
| `ليونجوارد_كور_بريفيليج_بريفيليج_بوليسي` | `lionguard.core.privilege.PrivilegePolicy` | دالة |
| `ليونجوارد_كور_بريفيليج_بريفيليج_ينجين` | `lionguard.core.privilege.PrivilegeEngine` | دالة |
| `ليونجوارد_كور_بريفيليج_بريفيليج_ينجين_تشيك` | `lionguard.core.privilege.PrivilegeEngine.check` | دالة |
| `ليونجوارد_كور_بريفيليج_بريفيليج_ينجين_جلب_إحصاءات` | `lionguard.core.privilege.PrivilegeEngine.get_stats` | دالة |
| `ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل` | `lionguard.core.privilege.PermissionLevel` | دالة |
| `ليونجوارد_كور_بريفيليج_تول_بوليسي` | `lionguard.core.privilege.ToolPolicy` | دالة |
| `ليونجوارد_كور_تول_بارسير_تول_بارسير` | `lionguard.core.tool_parser.ToolParser` | دالة |
| `ليونجوارد_كور_تول_بارسير_تول_بارسير_بارس` | `lionguard.core.tool_parser.ToolParser.parse` | دالة |
| `ليونجوارد_كور_تول_بارسير_تول_بارسير_تشيك_خطأ_كومبليتيون` | `lionguard.core.tool_parser.ToolParser.check_false_completion` | دالة |
| `ليونجوارد_كور_تول_بارسير_تول_بارسير_جلب_إحصاءات` | `lionguard.core.tool_parser.ToolParser.get_stats` | دالة |
| `ليونجوارد_كور_تول_بارسير_تول_بارسير_سكان_كونتينت_ينجيستيون` | `lionguard.core.tool_parser.ToolParser.scan_content_ingestion` | دالة |
| `ليونجوارد_كور_جوارد_بروباجاتيون_تراكير` | `lionguard.core.guard.PropagationTracker` | دالة |
| `ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_جلب_إحصاءات` | `lionguard.core.guard.PropagationTracker.get_stats` | دالة |
| `ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_ريكورد_ثريت` | `lionguard.core.guard.PropagationTracker.record_threat` | دالة |
| `ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_ريليس` | `lionguard.core.guard.PropagationTracker.release` | دالة |
| `ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_فينجيربرينت` | `lionguard.core.guard.PropagationTracker.fingerprint` | دالة |
| `ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_هل_كوارانتينيد` | `lionguard.core.guard.PropagationTracker.is_quarantined` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد` | `lionguard.core.guard.Lionguard` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_جلب_ستاتوس` | `lionguard.core.guard.Lionguard.get_status` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_سكان_اوتبوت` | `lionguard.core.guard.Lionguard.scan_output` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_سكان_اوديو` | `lionguard.core.guard.Lionguard.scan_audio` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_سكان_تول_استدعاء` | `lionguard.core.guard.Lionguard.scan_tool_call` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_سكان_تول_نتيجة` | `lionguard.core.guard.Lionguard.scan_tool_result` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_سكان_كونتينت` | `lionguard.core.guard.Lionguard.scan_content` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_سكان_ميساج` | `lionguard.core.guard.Lionguard.scan_message` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_سكان_يماج` | `lionguard.core.guard.Lionguard.scan_image` | دالة |
| `ليونجوارد_كور_جوارد_ليونجوارد_فيريفي_تول_كومبليتيون` | `lionguard.core.guard.Lionguard.verify_tool_completion` | دالة |
| `ليونجوارد_كور_سيركويت_بريكير_بريكير_إعداد` | `lionguard.core.circuit_breaker.BreakerConfig` | دالة |
| `ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير` | `lionguard.core.circuit_breaker.CircuitBreaker` | دالة |
| `ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_جلب_إحصاءات` | `lionguard.core.circuit_breaker.CircuitBreaker.get_stats` | دالة |
| `ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_ريسيت` | `lionguard.core.circuit_breaker.CircuitBreaker.reset` | دالة |
| `ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_ريكورد_يفينت` | `lionguard.core.circuit_breaker.CircuitBreaker.record_event` | دالة |
| `ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_هل_افتح` | `lionguard.core.circuit_breaker.CircuitBreaker.is_open` | دالة |
| `ليونجوارد_كور_سينتينيل_سكان_نتيجة` | `lionguard.core.sentinel.ScanResult` | دالة |
| `ليونجوارد_كور_سينتينيل_سينتينيل` | `lionguard.core.sentinel.Sentinel` | دالة |
| `ليونجوارد_كور_سينتينيل_سينتينيل_جلب_إحصاءات` | `lionguard.core.sentinel.Sentinel.get_stats` | دالة |
| `ليونجوارد_كور_سينتينيل_سينتينيل_سكان_اوتبوت` | `lionguard.core.sentinel.Sentinel.scan_output` | دالة |
| `ليونجوارد_كور_سينتينيل_سينتينيل_سكان_تول_نتيجة` | `lionguard.core.sentinel.Sentinel.scan_tool_result` | دالة |
| `ليونجوارد_كور_سينتينيل_سينتينيل_سكان_ينبوت` | `lionguard.core.sentinel.Sentinel.scan_input` | دالة |
| `ليونجوارد_كور_سينتينيل_فيرديكت` | `lionguard.core.sentinel.Verdict` | دالة |
| `ليونجوارد_كور_ليدجير_استدعاء_ريكورد` | `lionguard.core.ledger.CallRecord` | دالة |
| `ليونجوارد_كور_ليدجير_جلب_ليدجير` | `lionguard.core.ledger.get_ledger` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير` | `lionguard.core.ledger.Ledger` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_إعداد` | `lionguard.core.ledger.LedgerConfig` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_جلب_اجينت_بريكدون` | `lionguard.core.ledger.Ledger.get_agent_breakdown` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_جلب_بروفيدير_بريكدون` | `lionguard.core.ledger.Ledger.get_provider_breakdown` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_جلب_تودي_سوماري` | `lionguard.core.ledger.Ledger.get_today_summary` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_جلب_سيسيون_سوماري` | `lionguard.core.ledger.Ledger.get_session_summary` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_ريكورد_استدعاء` | `lionguard.core.ledger.Ledger.record_call` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_ريكورد_فروم_ريسبونس` | `lionguard.core.ledger.Ledger.record_from_response` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_فورمات_ستاتوس` | `lionguard.core.ledger.Ledger.format_status` | دالة |
| `ليونجوارد_كور_ليدجير_ليدجير_كاب_يكسيديد` | `lionguard.core.ledger.LedgerCapExceeded` | دالة |
| `ليونجوارد_كور_موديل_راوتير_موديل_إعداد` | `lionguard.core.model_router.ModelConfig` | دالة |
| `ليونجوارد_كور_موديل_راوتير_موديل_راوتير` | `lionguard.core.model_router.ModelRouter` | دالة |
| `ليونجوارد_كور_موديل_راوتير_موديل_راوتير_استدعاء` | `lionguard.core.model_router.ModelRouter.call` | دالة |
| `ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور` | `lionguard.core.multimodal.AudioPreprocessor` | دالة |
| `ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور_اناليز_واف_هيدير` | `lionguard.core.multimodal.AudioPreprocessor.analyze_wav_header` | دالة |
| `ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور_جلب_إحصاءات` | `lionguard.core.multimodal.AudioPreprocessor.get_stats` | دالة |
| `ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور_ريكوميند_ترانسكود_كوماند` | `lionguard.core.multimodal.AudioPreprocessor.recommend_transcode_command` | دالة |
| `ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد` | `lionguard.core.multimodal.MultimodalGuard` | دالة |
| `ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_جلب_إحصاءات` | `lionguard.core.multimodal.MultimodalGuard.get_stats` | دالة |
| `ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_سكان_اوديو` | `lionguard.core.multimodal.MultimodalGuard.scan_audio` | دالة |
| `ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_سكان_يماج` | `lionguard.core.multimodal.MultimodalGuard.scan_image` | دالة |
| `ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_سكان_يماج_بايتات` | `lionguard.core.multimodal.MultimodalGuard.scan_image_bytes` | دالة |
| `ليونجوارد_كور_مولتيمودال_مولتيمودال_سكان_نتيجة` | `lionguard.core.multimodal.MultimodalScanResult` | دالة |
| `ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور` | `lionguard.core.multimodal.ImagePreprocessor` | دالة |
| `ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور_جلب_إحصاءات` | `lionguard.core.multimodal.ImagePreprocessor.get_stats` | دالة |
| `ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور_سانيتيز` | `lionguard.core.multimodal.ImagePreprocessor.sanitize` | دالة |
| `ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور_سانيتيز_بايتات` | `lionguard.core.multimodal.ImagePreprocessor.sanitize_bytes` | دالة |
| `ليونجوارد_دين_اب_CTK_افيلابل` | `lionguard.den.app.CTK_AVAILABLE` | ثابت |
| `ليونجوارد_دين_اب_ريكويستس_افيلابل` | `lionguard.den.app.REQUESTS_AVAILABLE` | ثابت |
| `ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_ALLOW` | `lionguard.core.privilege.PermissionLevel.ALLOW` | ثابت |
| `ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_ASK` | `lionguard.core.privilege.PermissionLevel.ASK` | ثابت |
| `ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_DENY` | `lionguard.core.privilege.PermissionLevel.DENY` | ثابت |
| `ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_كونفيرم` | `lionguard.core.privilege.PermissionLevel.CONFIRM` | ثابت |
| `ليونجوارد_كور_سينتينيل_سينتينيل_برومبت` | `lionguard.core.sentinel.SENTINEL_PROMPT` | ثابت |
| `ليونجوارد_كور_سينتينيل_فيرديكت_BLOCK` | `lionguard.core.sentinel.Verdict.BLOCK` | ثابت |
| `ليونجوارد_كور_سينتينيل_فيرديكت_FLAG` | `lionguard.core.sentinel.Verdict.FLAG` | ثابت |
| `ليونجوارد_كور_سينتينيل_فيرديكت_PASS` | `lionguard.core.sentinel.Verdict.PASS` | ثابت |
| `ليونجوارد_كور_مولتيمودال_HAS_بيلو` | `lionguard.core.multimodal.HAS_PILLOW` | ثابت |
