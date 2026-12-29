Last updated: 2026-12-04

# مكتبة pyngrok للغة APL

مكتبة pyngrok للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyngrok`.

## التثبيت

```
عمار مكتبة تحميل pyngrok
```

أو من داخل مشروعك:

```apl
استورد pyngrok
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyngrok`، فلازم تكون متسطبة:

```
pip install pyngrok
```

## الكلمات اللي بتضيفها

**77 عنصراً عربياً** (الدوال: 71، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينجروك_اجينت_احذف_ريكويستس` | `pyngrok.agent.delete_requests` | دالة |
| `بينجروك_اجينت_جلب_اجينت_ستاتوس` | `pyngrok.agent.get_agent_status` | دالة |
| `بينجروك_اجينت_جلب_ريكويست` | `pyngrok.agent.get_request` | دالة |
| `بينجروك_اجينت_جلب_ريكويستس` | `pyngrok.agent.get_requests` | دالة |
| `بينجروك_اجينت_ريبلي_ريكويست` | `pyngrok.agent.replay_request` | دالة |
| `بينجروك_اجينت_كابتوريد_ريكويست` | `pyngrok.agent.CapturedRequest` | دالة |
| `بينجروك_اجينت_نجروك_اجينت` | `pyngrok.agent.NgrokAgent` | دالة |
| `بينجروك_استثناء_بينجروك_خطأ` | `pyngrok.exception.PyngrokError` | دالة |
| `بينجروك_استثناء_بينجروك_سيكوريتي_خطأ` | `pyngrok.exception.PyngrokSecurityError` | دالة |
| `بينجروك_استثناء_بينجروك_نجروك_HTTP_خطأ` | `pyngrok.exception.PyngrokNgrokHTTPError` | دالة |
| `بينجروك_استثناء_بينجروك_نجروك_URL_خطأ` | `pyngrok.exception.PyngrokNgrokURLError` | دالة |
| `بينجروك_استثناء_بينجروك_نجروك_خطأ` | `pyngrok.exception.PyngrokNgrokError` | دالة |
| `بينجروك_استثناء_بينجروك_نجروك_ينستال_خطأ` | `pyngrok.exception.PyngrokNgrokInstallError` | دالة |
| `بينجروك_بروسيس_جلب_بروسيس` | `pyngrok.process.get_process` | دالة |
| `بينجروك_بروسيس_شغّل_بروسيس` | `pyngrok.process.run_process` | دالة |
| `بينجروك_بروسيس_ضبط_ابي_مفتاح` | `pyngrok.process.set_api_key` | دالة |
| `بينجروك_بروسيس_ضبط_اوث_توكين` | `pyngrok.process.set_auth_token` | دالة |
| `بينجروك_بروسيس_كابتور_شغّل_بروسيس` | `pyngrok.process.capture_run_process` | دالة |
| `بينجروك_بروسيس_كيل_بروسيس` | `pyngrok.process.kill_process` | دالة |
| `بينجروك_بروسيس_نجروك_بروسيس` | `pyngrok.process.NgrokProcess` | دالة |
| `بينجروك_بروسيس_نجروك_بروسيس_إيقاف_مونيتور_ثريد` | `pyngrok.process.NgrokProcess.stop_monitor_thread` | دالة |
| `بينجروك_بروسيس_نجروك_بروسيس_بدء_مونيتور_ثريد` | `pyngrok.process.NgrokProcess.start_monitor_thread` | دالة |
| `بينجروك_بروسيس_نجروك_بروسيس_هيلثي` | `pyngrok.process.NgrokProcess.healthy` | دالة |
| `بينجروك_بروسيس_هل_بروسيس_رونينج` | `pyngrok.process.is_process_running` | دالة |
| `بينجروك_سجل_نجروك_سجل` | `pyngrok.log.NgrokLog` | دالة |
| `بينجروك_كونف_بينجروك_إعداد` | `pyngrok.conf.PyngrokConfig` | دالة |
| `بينجروك_كونف_جلب_إعداد_مسار` | `pyngrok.conf.get_config_path` | دالة |
| `بينجروك_كونف_جلب_افتراضي` | `pyngrok.conf.get_default` | دالة |
| `بينجروك_كونف_ضبط_افتراضي` | `pyngrok.conf.set_default` | دالة |
| `بينجروك_نجروك_ابي` | `pyngrok.ngrok.api` | دالة |
| `بينجروك_نجروك_ابي_ريكويست` | `pyngrok.ngrok.api_request` | دالة |
| `بينجروك_نجروك_جلب_تونيلس` | `pyngrok.ngrok.get_tunnels` | دالة |
| `بينجروك_نجروك_جلب_فيرسيون` | `pyngrok.ngrok.get_version` | دالة |
| `بينجروك_نجروك_جلب_نجروك_بروسيس` | `pyngrok.ngrok.get_ngrok_process` | دالة |
| `بينجروك_نجروك_حدّث` | `pyngrok.ngrok.update` | دالة |
| `بينجروك_نجروك_ديسكونيكت` | `pyngrok.ngrok.disconnect` | دالة |
| `بينجروك_نجروك_شغّل` | `pyngrok.ngrok.run` | دالة |
| `بينجروك_نجروك_ضبط_ابي_مفتاح` | `pyngrok.ngrok.set_api_key` | دالة |
| `بينجروك_نجروك_ضبط_اوث_توكين` | `pyngrok.ngrok.set_auth_token` | دالة |
| `بينجروك_نجروك_كونيكت` | `pyngrok.ngrok.connect` | دالة |
| `بينجروك_نجروك_كونيكت_كل` | `pyngrok.ngrok.connect_all` | دالة |
| `بينجروك_نجروك_كيل` | `pyngrok.ngrok.kill` | دالة |
| `بينجروك_نجروك_مين` | `pyngrok.ngrok.main` | دالة |
| `بينجروك_نجروك_نجروك_ابي_ريسبونس` | `pyngrok.ngrok.NgrokApiResponse` | دالة |
| `بينجروك_نجروك_نجروك_ابي_ريسبونس_فروم_بودي` | `pyngrok.ngrok.NgrokApiResponse.from_body` | دالة |
| `بينجروك_نجروك_نجروك_تونيل` | `pyngrok.ngrok.NgrokTunnel` | دالة |
| `بينجروك_نجروك_نجروك_تونيل_ريفريش_ميتريكس` | `pyngrok.ngrok.NgrokTunnel.refresh_metrics` | دالة |
| `بينجروك_نجروك_ينستال_نجروك` | `pyngrok.ngrok.install_ngrok` | دالة |
| `بينجروك_ينستالير_جلب_ارتش` | `pyngrok.installer.get_arch` | دالة |
| `بينجروك_ينستالير_جلب_افتراضي_إعداد` | `pyngrok.installer.get_default_config` | دالة |
| `بينجروك_ينستالير_جلب_افتراضي_نجروك_دير` | `pyngrok.installer.get_default_ngrok_dir` | دالة |
| `بينجروك_ينستالير_جلب_سيستيم` | `pyngrok.installer.get_system` | دالة |
| `بينجروك_ينستالير_جلب_نجروك_إعداد` | `pyngrok.installer.get_ngrok_config` | دالة |
| `بينجروك_ينستالير_جلب_نجروك_بين` | `pyngrok.installer.get_ngrok_bin` | دالة |
| `بينجروك_ينستالير_جلب_نجروك_كدن_ورل` | `pyngrok.installer.get_ngrok_cdn_url` | دالة |
| `بينجروك_ينستالير_فاليدات_إعداد` | `pyngrok.installer.validate_config` | دالة |
| `بينجروك_ينستالير_ينستال_افتراضي_إعداد` | `pyngrok.installer.install_default_config` | دالة |
| `بينجروك_ينستالير_ينستال_نجروك` | `pyngrok.installer.install_ngrok` | دالة |
| `بينجروك_يو_ابي` | `pyngrok.aio.api` | دالة |
| `بينجروك_يو_ابي_ريكويست` | `pyngrok.aio.api_request` | دالة |
| `بينجروك_يو_جلب_تونيلس` | `pyngrok.aio.get_tunnels` | دالة |
| `بينجروك_يو_جلب_فيرسيون` | `pyngrok.aio.get_version` | دالة |
| `بينجروك_يو_جلب_نجروك_بروسيس` | `pyngrok.aio.get_ngrok_process` | دالة |
| `بينجروك_يو_حدّث` | `pyngrok.aio.update` | دالة |
| `بينجروك_يو_ديسكونيكت` | `pyngrok.aio.disconnect` | دالة |
| `بينجروك_يو_ضبط_ابي_مفتاح` | `pyngrok.aio.set_api_key` | دالة |
| `بينجروك_يو_ضبط_اوث_توكين` | `pyngrok.aio.set_auth_token` | دالة |
| `بينجروك_يو_كونيكت` | `pyngrok.aio.connect` | دالة |
| `بينجروك_يو_كونيكت_كل` | `pyngrok.aio.connect_all` | دالة |
| `بينجروك_يو_كيل` | `pyngrok.aio.kill` | دالة |
| `بينجروك_يو_ينستال_نجروك` | `pyngrok.aio.install_ngrok` | دالة |
| `بينجروك_كونف_افتراضي_NGROK_DIR` | `pyngrok.conf.DEFAULT_NGROK_DIR` | ثابت |
| `بينجروك_كونف_افتراضي_NGROK_PATH` | `pyngrok.conf.DEFAULT_NGROK_PATH` | ثابت |
| `بينجروك_كونف_افتراضي_NGROK_إعداد_PATH` | `pyngrok.conf.DEFAULT_NGROK_CONFIG_PATH` | ثابت |
| `بينجروك_ينستالير_CDN_URL_بريفيكس` | `pyngrok.installer.CDN_URL_PREFIX` | ثابت |
| `بينجروك_ينستالير_افتراضي_RETRY_COUNT` | `pyngrok.installer.DEFAULT_RETRY_COUNT` | ثابت |
| `بينجروك_ينستالير_افتراضي_دونلود_مهلة` | `pyngrok.installer.DEFAULT_DOWNLOAD_TIMEOUT` | ثابت |
