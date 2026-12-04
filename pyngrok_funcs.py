"""مولّد تلقائياً — مكتبة pyngrok لـ APL.

مكتبة pyngrok للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyngrok، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYNGROK_FUNCS = {
    "بينجروك_اجينت_احذف_ريكويستس": "pyngrok.agent.delete_requests",
    "بينجروك_اجينت_جلب_اجينت_ستاتوس": "pyngrok.agent.get_agent_status",
    "بينجروك_اجينت_جلب_ريكويست": "pyngrok.agent.get_request",
    "بينجروك_اجينت_جلب_ريكويستس": "pyngrok.agent.get_requests",
    "بينجروك_اجينت_ريبلي_ريكويست": "pyngrok.agent.replay_request",
    "بينجروك_اجينت_كابتوريد_ريكويست": "pyngrok.agent.CapturedRequest",
    "بينجروك_اجينت_نجروك_اجينت": "pyngrok.agent.NgrokAgent",
    "بينجروك_استثناء_بينجروك_خطأ": "pyngrok.exception.PyngrokError",
    "بينجروك_استثناء_بينجروك_سيكوريتي_خطأ": "pyngrok.exception.PyngrokSecurityError",
    "بينجروك_استثناء_بينجروك_نجروك_HTTP_خطأ": "pyngrok.exception.PyngrokNgrokHTTPError",
    "بينجروك_استثناء_بينجروك_نجروك_URL_خطأ": "pyngrok.exception.PyngrokNgrokURLError",
    "بينجروك_استثناء_بينجروك_نجروك_خطأ": "pyngrok.exception.PyngrokNgrokError",
    "بينجروك_استثناء_بينجروك_نجروك_ينستال_خطأ": "pyngrok.exception.PyngrokNgrokInstallError",
    "بينجروك_بروسيس_جلب_بروسيس": "pyngrok.process.get_process",
    "بينجروك_بروسيس_شغّل_بروسيس": "pyngrok.process.run_process",
    "بينجروك_بروسيس_ضبط_ابي_مفتاح": "pyngrok.process.set_api_key",
    "بينجروك_بروسيس_ضبط_اوث_توكين": "pyngrok.process.set_auth_token",
    "بينجروك_بروسيس_كابتور_شغّل_بروسيس": "pyngrok.process.capture_run_process",
    "بينجروك_بروسيس_كيل_بروسيس": "pyngrok.process.kill_process",
    "بينجروك_بروسيس_نجروك_بروسيس": "pyngrok.process.NgrokProcess",
    "بينجروك_بروسيس_نجروك_بروسيس_إيقاف_مونيتور_ثريد": "pyngrok.process.NgrokProcess.stop_monitor_thread",
    "بينجروك_بروسيس_نجروك_بروسيس_بدء_مونيتور_ثريد": "pyngrok.process.NgrokProcess.start_monitor_thread",
    "بينجروك_بروسيس_نجروك_بروسيس_هيلثي": "pyngrok.process.NgrokProcess.healthy",
    "بينجروك_بروسيس_هل_بروسيس_رونينج": "pyngrok.process.is_process_running",
    "بينجروك_سجل_نجروك_سجل": "pyngrok.log.NgrokLog",
    "بينجروك_كونف_بينجروك_إعداد": "pyngrok.conf.PyngrokConfig",
    "بينجروك_كونف_جلب_إعداد_مسار": "pyngrok.conf.get_config_path",
    "بينجروك_كونف_جلب_افتراضي": "pyngrok.conf.get_default",
    "بينجروك_كونف_ضبط_افتراضي": "pyngrok.conf.set_default",
    "بينجروك_نجروك_ابي": "pyngrok.ngrok.api",
    "بينجروك_نجروك_ابي_ريكويست": "pyngrok.ngrok.api_request",
    "بينجروك_نجروك_جلب_تونيلس": "pyngrok.ngrok.get_tunnels",
    "بينجروك_نجروك_جلب_فيرسيون": "pyngrok.ngrok.get_version",
    "بينجروك_نجروك_جلب_نجروك_بروسيس": "pyngrok.ngrok.get_ngrok_process",
    "بينجروك_نجروك_حدّث": "pyngrok.ngrok.update",
    "بينجروك_نجروك_ديسكونيكت": "pyngrok.ngrok.disconnect",
    "بينجروك_نجروك_شغّل": "pyngrok.ngrok.run",
    "بينجروك_نجروك_ضبط_ابي_مفتاح": "pyngrok.ngrok.set_api_key",
    "بينجروك_نجروك_ضبط_اوث_توكين": "pyngrok.ngrok.set_auth_token",
    "بينجروك_نجروك_كونيكت": "pyngrok.ngrok.connect",
    "بينجروك_نجروك_كونيكت_كل": "pyngrok.ngrok.connect_all",
    "بينجروك_نجروك_كيل": "pyngrok.ngrok.kill",
    "بينجروك_نجروك_مين": "pyngrok.ngrok.main",
    "بينجروك_نجروك_نجروك_ابي_ريسبونس": "pyngrok.ngrok.NgrokApiResponse",
    "بينجروك_نجروك_نجروك_ابي_ريسبونس_فروم_بودي": "pyngrok.ngrok.NgrokApiResponse.from_body",
    "بينجروك_نجروك_نجروك_تونيل": "pyngrok.ngrok.NgrokTunnel",
    "بينجروك_نجروك_نجروك_تونيل_ريفريش_ميتريكس": "pyngrok.ngrok.NgrokTunnel.refresh_metrics",
    "بينجروك_نجروك_ينستال_نجروك": "pyngrok.ngrok.install_ngrok",
    "بينجروك_ينستالير_جلب_ارتش": "pyngrok.installer.get_arch",
    "بينجروك_ينستالير_جلب_افتراضي_إعداد": "pyngrok.installer.get_default_config",
    "بينجروك_ينستالير_جلب_افتراضي_نجروك_دير": "pyngrok.installer.get_default_ngrok_dir",
    "بينجروك_ينستالير_جلب_سيستيم": "pyngrok.installer.get_system",
    "بينجروك_ينستالير_جلب_نجروك_إعداد": "pyngrok.installer.get_ngrok_config",
    "بينجروك_ينستالير_جلب_نجروك_بين": "pyngrok.installer.get_ngrok_bin",
    "بينجروك_ينستالير_جلب_نجروك_كدن_ورل": "pyngrok.installer.get_ngrok_cdn_url",
    "بينجروك_ينستالير_فاليدات_إعداد": "pyngrok.installer.validate_config",
    "بينجروك_ينستالير_ينستال_افتراضي_إعداد": "pyngrok.installer.install_default_config",
    "بينجروك_ينستالير_ينستال_نجروك": "pyngrok.installer.install_ngrok",
    "بينجروك_يو_ابي": "pyngrok.aio.api",
    "بينجروك_يو_ابي_ريكويست": "pyngrok.aio.api_request",
    "بينجروك_يو_جلب_تونيلس": "pyngrok.aio.get_tunnels",
    "بينجروك_يو_جلب_فيرسيون": "pyngrok.aio.get_version",
    "بينجروك_يو_جلب_نجروك_بروسيس": "pyngrok.aio.get_ngrok_process",
    "بينجروك_يو_حدّث": "pyngrok.aio.update",
    "بينجروك_يو_ديسكونيكت": "pyngrok.aio.disconnect",
    "بينجروك_يو_ضبط_ابي_مفتاح": "pyngrok.aio.set_api_key",
    "بينجروك_يو_ضبط_اوث_توكين": "pyngrok.aio.set_auth_token",
    "بينجروك_يو_كونيكت": "pyngrok.aio.connect",
    "بينجروك_يو_كونيكت_كل": "pyngrok.aio.connect_all",
    "بينجروك_يو_كيل": "pyngrok.aio.kill",
    "بينجروك_يو_ينستال_نجروك": "pyngrok.aio.install_ngrok",
}

PYNGROK_CONSTS = {
    "بينجروك_كونف_افتراضي_NGROK_DIR": "pyngrok.conf.DEFAULT_NGROK_DIR",
    "بينجروك_كونف_افتراضي_NGROK_PATH": "pyngrok.conf.DEFAULT_NGROK_PATH",
    "بينجروك_كونف_افتراضي_NGROK_إعداد_PATH": "pyngrok.conf.DEFAULT_NGROK_CONFIG_PATH",
    "بينجروك_ينستالير_CDN_URL_بريفيكس": "pyngrok.installer.CDN_URL_PREFIX",
    "بينجروك_ينستالير_افتراضي_RETRY_COUNT": "pyngrok.installer.DEFAULT_RETRY_COUNT",
    "بينجروك_ينستالير_افتراضي_دونلود_مهلة": "pyngrok.installer.DEFAULT_DOWNLOAD_TIMEOUT",
}

IMPORT_MODULES = ['pyngrok', 'pyngrok.agent', 'pyngrok.aio', 'pyngrok.conf', 'pyngrok.exception', 'pyngrok.installer', 'pyngrok.log', 'pyngrok.ngrok', 'pyngrok.process']
IMPORT_CHECK = r"(?<![\w.])(?:pyngrok)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYNGROK_HELP = [
    "# pyngrok - مكتبة pyngrok للغة APL",
]

_PYNGROK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyngrok_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYNGROK_CONSTS:
        return PYNGROK_CONSTS[word]
    if word in PYNGROK_FUNCS:
        return PYNGROK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYNGROK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYNGROK_TOKEN.sub(_pyngrok_replace, text)
