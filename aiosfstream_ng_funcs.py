"""مولّد تلقائياً — مكتبة aiosfstream_ng لـ APL.

مكتبة aiosfstream_ng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiosfstream_ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOSFSTREAM_NG_FUNCS = {
    "يوسفستريم_نج_اوث_اوثينتيكاتور_أساس": "aiosfstream_ng.auth.AuthenticatorBase",
    "يوسفستريم_نج_اوث_اوثينتيكاتور_أساس_اوتجوينج": "aiosfstream_ng.auth.AuthenticatorBase.outgoing",
    "يوسفستريم_نج_اوث_اوثينتيكاتور_أساس_اوثينتيكات": "aiosfstream_ng.auth.AuthenticatorBase.authenticate",
    "يوسفستريم_نج_اوث_اوثينتيكاتور_أساس_ينكومينج": "aiosfstream_ng.auth.AuthenticatorBase.incoming",
    "يوسفستريم_نج_اوث_باسورد_اوثينتيكاتور": "aiosfstream_ng.auth.PasswordAuthenticator",
    "يوسفستريم_نج_اوث_ريفريش_توكين_اوثينتيكاتور": "aiosfstream_ng.auth.RefreshTokenAuthenticator",
    "يوسفستريم_نج_ريبلي_افتراضي_ريبلي_يد_ميكسين": "aiosfstream_ng.replay.DefaultReplayIdMixin",
    "يوسفستريم_نج_ريبلي_افتراضي_ريبلي_يد_ميكسين_جلب_ريبلي_يد": "aiosfstream_ng.replay.DefaultReplayIdMixin.get_replay_id",
    "يوسفستريم_نج_ريبلي_افتراضي_مابينج_ستوراج": "aiosfstream_ng.replay.DefaultMappingStorage",
    "يوسفستريم_نج_ريبلي_ريبلي_خيار": "aiosfstream_ng.replay.ReplayOption",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير": "aiosfstream_ng.replay.ReplayMarker",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج": "aiosfstream_ng.replay.ReplayMarkerStorage",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_أدرج_ريبلي_يد": "aiosfstream_ng.replay.ReplayMarkerStorage.insert_replay_id",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_اوتجوينج": "aiosfstream_ng.replay.ReplayMarkerStorage.outgoing",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_جلب_ريبلي_ماركير": "aiosfstream_ng.replay.ReplayMarkerStorage.get_replay_marker",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_جلب_ريبلي_يد": "aiosfstream_ng.replay.ReplayMarkerStorage.get_replay_id",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_جلب_ميساج_تاريخ": "aiosfstream_ng.replay.ReplayMarkerStorage.get_message_date",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_ضبط_ريبلي_ماركير": "aiosfstream_ng.replay.ReplayMarkerStorage.set_replay_marker",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_كونتيكست_ماناجير": "aiosfstream_ng.replay.ReplayMarkerStorageContextManager",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_يكستراكت_ريبلي_يد": "aiosfstream_ng.replay.ReplayMarkerStorage.extract_replay_id",
    "يوسفستريم_نج_ريبلي_ريبلي_ماركير_ستوراج_ينكومينج": "aiosfstream_ng.replay.ReplayMarkerStorage.incoming",
    "يوسفستريم_نج_ريبلي_كونستانت_ريبلي_يد": "aiosfstream_ng.replay.ConstantReplayId",
    "يوسفستريم_نج_ريبلي_كونستانت_ريبلي_يد_جلب_ريبلي_ماركير": "aiosfstream_ng.replay.ConstantReplayId.get_replay_marker",
    "يوسفستريم_نج_ريبلي_كونستانت_ريبلي_يد_ضبط_ريبلي_ماركير": "aiosfstream_ng.replay.ConstantReplayId.set_replay_marker",
    "يوسفستريم_نج_ريبلي_مابينج_ستوراج": "aiosfstream_ng.replay.MappingStorage",
    "يوسفستريم_نج_ريبلي_مابينج_ستوراج_جلب_ريبلي_ماركير": "aiosfstream_ng.replay.MappingStorage.get_replay_marker",
    "يوسفستريم_نج_ريبلي_مابينج_ستوراج_ضبط_ريبلي_ماركير": "aiosfstream_ng.replay.MappingStorage.set_replay_marker",
    "يوسفستريم_نج_كلينت_ريبلي_ماركير_ستوراج_بوليسي": "aiosfstream_ng.client.ReplayMarkerStoragePolicy",
    "يوسفستريم_نج_كلينت_ساليسفورك_ستريمينج_كلينت": "aiosfstream_ng.client.SalesforceStreamingClient",
    "يوسفستريم_نج_كلينت_كلينت": "aiosfstream_ng.client.Client",
    "يوسفستريم_نج_كلينت_كلينت_أغلق": "aiosfstream_ng.client.Client.close",
    "يوسفستريم_نج_كلينت_كلينت_إنشاء_ريبلي_ستوراج": "aiosfstream_ng.client.Client.create_replay_storage",
    "يوسفستريم_نج_كلينت_كلينت_افتح": "aiosfstream_ng.client.Client.open",
    "يوسفستريم_نج_كلينت_كلينت_بوبليش": "aiosfstream_ng.client.Client.publish",
    "يوسفستريم_نج_كلينت_كلينت_جلب_كوميتد_ورل": "aiosfstream_ng.client.Client.get_cometd_url",
    "يوسفستريم_نج_كلينت_كلينت_ريسيف": "aiosfstream_ng.client.Client.receive",
    "يوسفستريم_نج_كلينت_كلينت_سوبسكريب": "aiosfstream_ng.client.Client.subscribe",
    "يوسفستريم_نج_كلينت_كلينت_ونسوبسكريب": "aiosfstream_ng.client.Client.unsubscribe",
    "يوسفستريم_نج_يكسيبتيونس_اوثينتيكاتيون_خطأ": "aiosfstream_ng.exceptions.AuthenticationError",
    "يوسفستريم_نج_يكسيبتيونس_ترانسبورت_خطأ": "aiosfstream_ng.exceptions.TransportError",
    "يوسفستريم_نج_يكسيبتيونس_ترانسبورت_كونيكتيون_كلوسيد": "aiosfstream_ng.exceptions.TransportConnectionClosed",
    "يوسفستريم_نج_يكسيبتيونس_ترانسبورت_مهلة_خطأ": "aiosfstream_ng.exceptions.TransportTimeoutError",
    "يوسفستريم_نج_يكسيبتيونس_ترانسبورت_ينفاليد_وبيراتيون": "aiosfstream_ng.exceptions.TransportInvalidOperation",
    "يوسفستريم_نج_يكسيبتيونس_ترانسلات_يرورس": "aiosfstream_ng.exceptions.translate_errors",
    "يوسفستريم_نج_يكسيبتيونس_ترانسلات_يرورس_كونتيكست": "aiosfstream_ng.exceptions.translate_errors_context",
    "يوسفستريم_نج_يكسيبتيونس_ريبلي_خطأ": "aiosfstream_ng.exceptions.ReplayError",
    "يوسفستريم_نج_يكسيبتيونس_سيرفير_خطأ": "aiosfstream_ng.exceptions.ServerError",
    "يوسفستريم_نج_يكسيبتيونس_كلينت_خطأ": "aiosfstream_ng.exceptions.ClientError",
    "يوسفستريم_نج_يكسيبتيونس_كلينت_ينفاليد_وبيراتيون": "aiosfstream_ng.exceptions.ClientInvalidOperation",
    "يوسفستريم_نج_يكسيبتيونس_يوسفستريم_استثناء": "aiosfstream_ng.exceptions.AiosfstreamException",
}

AIOSFSTREAM_NG_CONSTS = {
    "يوسفستريم_نج_اوث_TOKEN_URL": "aiosfstream_ng.auth.TOKEN_URL",
    "يوسفستريم_نج_اوث_ساندبوكس_TOKEN_URL": "aiosfstream_ng.auth.SANDBOX_TOKEN_URL",
    "يوسفستريم_نج_ريبلي_ريبلي_خيار_ALL_يفينتس": "aiosfstream_ng.replay.ReplayOption.ALL_EVENTS",
    "يوسفستريم_نج_ريبلي_ريبلي_خيار_NEW_يفينتس": "aiosfstream_ng.replay.ReplayOption.NEW_EVENTS",
    "يوسفستريم_نج_كلينت_API_فيرسيون": "aiosfstream_ng.client.API_VERSION",
    "يوسفستريم_نج_كلينت_كوميتد_PATH": "aiosfstream_ng.client.COMETD_PATH",
}

IMPORT_MODULES = ['aiosfstream_ng', 'aiosfstream_ng.auth', 'aiosfstream_ng.client', 'aiosfstream_ng.exceptions', 'aiosfstream_ng.replay']
IMPORT_CHECK = r"(?<![\w.])(?:aiosfstream_ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOSFSTREAM_NG_HELP = [
    "# aiosfstream_ng - مكتبة aiosfstream_ng للغة APL",
]

_AIOSFSTREAM_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiosfstream_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOSFSTREAM_NG_CONSTS:
        return AIOSFSTREAM_NG_CONSTS[word]
    if word in AIOSFSTREAM_NG_FUNCS:
        return AIOSFSTREAM_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOSFSTREAM_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOSFSTREAM_NG_TOKEN.sub(_aiosfstream_ng_replace, text)
