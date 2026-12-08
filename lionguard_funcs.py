"""مولّد تلقائياً — مكتبة lionguard لـ APL.

مكتبة lionguard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lionguard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIONGUARD_FUNCS = {
    "ليونجوارد_دين_اب_تشيك_ليسينس": "lionguard.den.app.check_license",
    "ليونجوارد_دين_اب_حمّل_إعداد": "lionguard.den.app.load_config",
    "ليونجوارد_دين_اب_دين_اب": "lionguard.den.app.DenApp",
    "ليونجوارد_دين_اب_دين_اب_شغّل": "lionguard.den.app.DenApp.run",
    "ليونجوارد_دين_اب_ساف_إعداد": "lionguard.den.app.save_config",
    "ليونجوارد_دين_اب_فعّل_ليسينس": "lionguard.den.app.activate_license",
    "ليونجوارد_دين_اب_فيتش_بوبا_درافتس": "lionguard.den.app.fetch_bubba_drafts",
    "ليونجوارد_دين_اب_فيتش_فليت_ستاتوس": "lionguard.den.app.fetch_fleet_status",
    "ليونجوارد_دين_اب_مين": "lionguard.den.app.main",
    "ليونجوارد_كلي_مين_مين": "lionguard.cli.main.main",
    "ليونجوارد_كور_اوديت_سجل_اوديت_لوجير": "lionguard.core.audit_log.AuditLogger",
    "ليونجوارد_كور_اوديت_سجل_اوديت_لوجير_جلب_إحصاءات": "lionguard.core.audit_log.AuditLogger.get_stats",
    "ليونجوارد_كور_اوديت_سجل_اوديت_لوجير_جلب_ريسينت": "lionguard.core.audit_log.AuditLogger.get_recent",
    "ليونجوارد_كور_اوديت_سجل_اوديت_لوجير_سجل": "lionguard.core.audit_log.AuditLogger.log",
    "ليونجوارد_كور_بريفيليج_بريفيليج_بوليسي": "lionguard.core.privilege.PrivilegePolicy",
    "ليونجوارد_كور_بريفيليج_بريفيليج_ينجين": "lionguard.core.privilege.PrivilegeEngine",
    "ليونجوارد_كور_بريفيليج_بريفيليج_ينجين_تشيك": "lionguard.core.privilege.PrivilegeEngine.check",
    "ليونجوارد_كور_بريفيليج_بريفيليج_ينجين_جلب_إحصاءات": "lionguard.core.privilege.PrivilegeEngine.get_stats",
    "ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل": "lionguard.core.privilege.PermissionLevel",
    "ليونجوارد_كور_بريفيليج_تول_بوليسي": "lionguard.core.privilege.ToolPolicy",
    "ليونجوارد_كور_تول_بارسير_تول_بارسير": "lionguard.core.tool_parser.ToolParser",
    "ليونجوارد_كور_تول_بارسير_تول_بارسير_بارس": "lionguard.core.tool_parser.ToolParser.parse",
    "ليونجوارد_كور_تول_بارسير_تول_بارسير_تشيك_خطأ_كومبليتيون": "lionguard.core.tool_parser.ToolParser.check_false_completion",
    "ليونجوارد_كور_تول_بارسير_تول_بارسير_جلب_إحصاءات": "lionguard.core.tool_parser.ToolParser.get_stats",
    "ليونجوارد_كور_تول_بارسير_تول_بارسير_سكان_كونتينت_ينجيستيون": "lionguard.core.tool_parser.ToolParser.scan_content_ingestion",
    "ليونجوارد_كور_جوارد_بروباجاتيون_تراكير": "lionguard.core.guard.PropagationTracker",
    "ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_جلب_إحصاءات": "lionguard.core.guard.PropagationTracker.get_stats",
    "ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_ريكورد_ثريت": "lionguard.core.guard.PropagationTracker.record_threat",
    "ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_ريليس": "lionguard.core.guard.PropagationTracker.release",
    "ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_فينجيربرينت": "lionguard.core.guard.PropagationTracker.fingerprint",
    "ليونجوارد_كور_جوارد_بروباجاتيون_تراكير_هل_كوارانتينيد": "lionguard.core.guard.PropagationTracker.is_quarantined",
    "ليونجوارد_كور_جوارد_ليونجوارد": "lionguard.core.guard.Lionguard",
    "ليونجوارد_كور_جوارد_ليونجوارد_جلب_ستاتوس": "lionguard.core.guard.Lionguard.get_status",
    "ليونجوارد_كور_جوارد_ليونجوارد_سكان_اوتبوت": "lionguard.core.guard.Lionguard.scan_output",
    "ليونجوارد_كور_جوارد_ليونجوارد_سكان_اوديو": "lionguard.core.guard.Lionguard.scan_audio",
    "ليونجوارد_كور_جوارد_ليونجوارد_سكان_تول_استدعاء": "lionguard.core.guard.Lionguard.scan_tool_call",
    "ليونجوارد_كور_جوارد_ليونجوارد_سكان_تول_نتيجة": "lionguard.core.guard.Lionguard.scan_tool_result",
    "ليونجوارد_كور_جوارد_ليونجوارد_سكان_كونتينت": "lionguard.core.guard.Lionguard.scan_content",
    "ليونجوارد_كور_جوارد_ليونجوارد_سكان_ميساج": "lionguard.core.guard.Lionguard.scan_message",
    "ليونجوارد_كور_جوارد_ليونجوارد_سكان_يماج": "lionguard.core.guard.Lionguard.scan_image",
    "ليونجوارد_كور_جوارد_ليونجوارد_فيريفي_تول_كومبليتيون": "lionguard.core.guard.Lionguard.verify_tool_completion",
    "ليونجوارد_كور_سيركويت_بريكير_بريكير_إعداد": "lionguard.core.circuit_breaker.BreakerConfig",
    "ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير": "lionguard.core.circuit_breaker.CircuitBreaker",
    "ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_جلب_إحصاءات": "lionguard.core.circuit_breaker.CircuitBreaker.get_stats",
    "ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_ريسيت": "lionguard.core.circuit_breaker.CircuitBreaker.reset",
    "ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_ريكورد_يفينت": "lionguard.core.circuit_breaker.CircuitBreaker.record_event",
    "ليونجوارد_كور_سيركويت_بريكير_سيركويت_بريكير_هل_افتح": "lionguard.core.circuit_breaker.CircuitBreaker.is_open",
    "ليونجوارد_كور_سينتينيل_سكان_نتيجة": "lionguard.core.sentinel.ScanResult",
    "ليونجوارد_كور_سينتينيل_سينتينيل": "lionguard.core.sentinel.Sentinel",
    "ليونجوارد_كور_سينتينيل_سينتينيل_جلب_إحصاءات": "lionguard.core.sentinel.Sentinel.get_stats",
    "ليونجوارد_كور_سينتينيل_سينتينيل_سكان_اوتبوت": "lionguard.core.sentinel.Sentinel.scan_output",
    "ليونجوارد_كور_سينتينيل_سينتينيل_سكان_تول_نتيجة": "lionguard.core.sentinel.Sentinel.scan_tool_result",
    "ليونجوارد_كور_سينتينيل_سينتينيل_سكان_ينبوت": "lionguard.core.sentinel.Sentinel.scan_input",
    "ليونجوارد_كور_سينتينيل_فيرديكت": "lionguard.core.sentinel.Verdict",
    "ليونجوارد_كور_ليدجير_استدعاء_ريكورد": "lionguard.core.ledger.CallRecord",
    "ليونجوارد_كور_ليدجير_جلب_ليدجير": "lionguard.core.ledger.get_ledger",
    "ليونجوارد_كور_ليدجير_ليدجير": "lionguard.core.ledger.Ledger",
    "ليونجوارد_كور_ليدجير_ليدجير_إعداد": "lionguard.core.ledger.LedgerConfig",
    "ليونجوارد_كور_ليدجير_ليدجير_جلب_اجينت_بريكدون": "lionguard.core.ledger.Ledger.get_agent_breakdown",
    "ليونجوارد_كور_ليدجير_ليدجير_جلب_بروفيدير_بريكدون": "lionguard.core.ledger.Ledger.get_provider_breakdown",
    "ليونجوارد_كور_ليدجير_ليدجير_جلب_تودي_سوماري": "lionguard.core.ledger.Ledger.get_today_summary",
    "ليونجوارد_كور_ليدجير_ليدجير_جلب_سيسيون_سوماري": "lionguard.core.ledger.Ledger.get_session_summary",
    "ليونجوارد_كور_ليدجير_ليدجير_ريكورد_استدعاء": "lionguard.core.ledger.Ledger.record_call",
    "ليونجوارد_كور_ليدجير_ليدجير_ريكورد_فروم_ريسبونس": "lionguard.core.ledger.Ledger.record_from_response",
    "ليونجوارد_كور_ليدجير_ليدجير_فورمات_ستاتوس": "lionguard.core.ledger.Ledger.format_status",
    "ليونجوارد_كور_ليدجير_ليدجير_كاب_يكسيديد": "lionguard.core.ledger.LedgerCapExceeded",
    "ليونجوارد_كور_موديل_راوتير_موديل_إعداد": "lionguard.core.model_router.ModelConfig",
    "ليونجوارد_كور_موديل_راوتير_موديل_راوتير": "lionguard.core.model_router.ModelRouter",
    "ليونجوارد_كور_موديل_راوتير_موديل_راوتير_استدعاء": "lionguard.core.model_router.ModelRouter.call",
    "ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور": "lionguard.core.multimodal.AudioPreprocessor",
    "ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور_اناليز_واف_هيدير": "lionguard.core.multimodal.AudioPreprocessor.analyze_wav_header",
    "ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور_جلب_إحصاءات": "lionguard.core.multimodal.AudioPreprocessor.get_stats",
    "ليونجوارد_كور_مولتيمودال_اوديو_بريبروسيسور_ريكوميند_ترانسكود_كوماند": "lionguard.core.multimodal.AudioPreprocessor.recommend_transcode_command",
    "ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد": "lionguard.core.multimodal.MultimodalGuard",
    "ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_جلب_إحصاءات": "lionguard.core.multimodal.MultimodalGuard.get_stats",
    "ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_سكان_اوديو": "lionguard.core.multimodal.MultimodalGuard.scan_audio",
    "ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_سكان_يماج": "lionguard.core.multimodal.MultimodalGuard.scan_image",
    "ليونجوارد_كور_مولتيمودال_مولتيمودال_جوارد_سكان_يماج_بايتات": "lionguard.core.multimodal.MultimodalGuard.scan_image_bytes",
    "ليونجوارد_كور_مولتيمودال_مولتيمودال_سكان_نتيجة": "lionguard.core.multimodal.MultimodalScanResult",
    "ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور": "lionguard.core.multimodal.ImagePreprocessor",
    "ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور_جلب_إحصاءات": "lionguard.core.multimodal.ImagePreprocessor.get_stats",
    "ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور_سانيتيز": "lionguard.core.multimodal.ImagePreprocessor.sanitize",
    "ليونجوارد_كور_مولتيمودال_يماج_بريبروسيسور_سانيتيز_بايتات": "lionguard.core.multimodal.ImagePreprocessor.sanitize_bytes",
}

LIONGUARD_CONSTS = {
    "ليونجوارد_دين_اب_CTK_افيلابل": "lionguard.den.app.CTK_AVAILABLE",
    "ليونجوارد_دين_اب_ريكويستس_افيلابل": "lionguard.den.app.REQUESTS_AVAILABLE",
    "ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_ALLOW": "lionguard.core.privilege.PermissionLevel.ALLOW",
    "ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_ASK": "lionguard.core.privilege.PermissionLevel.ASK",
    "ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_DENY": "lionguard.core.privilege.PermissionLevel.DENY",
    "ليونجوارد_كور_بريفيليج_بيرميسيون_ليفيل_كونفيرم": "lionguard.core.privilege.PermissionLevel.CONFIRM",
    "ليونجوارد_كور_سينتينيل_سينتينيل_برومبت": "lionguard.core.sentinel.SENTINEL_PROMPT",
    "ليونجوارد_كور_سينتينيل_فيرديكت_BLOCK": "lionguard.core.sentinel.Verdict.BLOCK",
    "ليونجوارد_كور_سينتينيل_فيرديكت_FLAG": "lionguard.core.sentinel.Verdict.FLAG",
    "ليونجوارد_كور_سينتينيل_فيرديكت_PASS": "lionguard.core.sentinel.Verdict.PASS",
    "ليونجوارد_كور_مولتيمودال_HAS_بيلو": "lionguard.core.multimodal.HAS_PILLOW",
}

IMPORT_MODULES = ['lionguard', 'lionguard.cli.main', 'lionguard.core.audit_log', 'lionguard.core.circuit_breaker', 'lionguard.core.guard', 'lionguard.core.ledger', 'lionguard.core.model_router', 'lionguard.core.multimodal', 'lionguard.core.privilege', 'lionguard.core.sentinel', 'lionguard.core.tool_parser', 'lionguard.den.app']
IMPORT_CHECK = r"(?<![\w.])(?:lionguard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIONGUARD_HELP = [
    "# lionguard - مكتبة lionguard للغة APL",
]

_LIONGUARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lionguard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIONGUARD_CONSTS:
        return LIONGUARD_CONSTS[word]
    if word in LIONGUARD_FUNCS:
        return LIONGUARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIONGUARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIONGUARD_TOKEN.sub(_lionguard_replace, text)
