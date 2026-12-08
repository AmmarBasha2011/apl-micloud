"""مولّد تلقائياً — مكتبة micloud لـ APL.

مكتبة micloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية micloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MICLOUD_FUNCS = {
    "ميكلاود_ميكلاود_مي_كلاود": "micloud.micloud.MiCloud",
    "ميكلاود_ميكلاود_مي_كلاود_جلب_توكين": "micloud.micloud.MiCloud.get_token",
    "ميكلاود_ميكلاود_مي_كلاود_جلب_ديفيسيس": "micloud.micloud.MiCloud.get_devices",
    "ميكلاود_ميكلاود_مي_كلاود_ريكويست": "micloud.micloud.MiCloud.request",
    "ميكلاود_ميكلاود_مي_كلاود_ريكويست_كاونتري": "micloud.micloud.MiCloud.request_country",
    "ميكلاود_ميكلاود_مي_كلاود_لوجين": "micloud.micloud.MiCloud.login",
    "ميكلاود_ميكلاوديكسيبتيون_مي_كلاود_استثناء": "micloud.micloudexception.MiCloudException",
    "ميكلاود_ميكلاوديكسيبتيون_مي_كلاود_اكسيس_دينيد": "micloud.micloudexception.MiCloudAccessDenied",
    "ميكلاود_ميوتسبيك_ميوت_سبيك": "micloud.miotspec.MiotSpec",
    "ميكلاود_ميوتسبيك_ميوت_سبيك_جلب_سبيك_فور_ورن": "micloud.miotspec.MiotSpec.get_spec_for_urn",
    "ميكلاود_ميوتسبيك_ميوت_سبيك_جلب_سبيكس": "micloud.miotspec.MiotSpec.get_specs",
    "ميكلاود_ميوتسبيك_ميوت_سبيك_جلب_ستاندارد_أنواع": "micloud.miotspec.MiotSpec.get_standard_types",
    "ميكلاود_ميوتسبيك_ميوت_سبيك_جلب_ستاندارد_نوع_سبيك": "micloud.miotspec.MiotSpec.get_standard_type_spec",
    "ميكلاود_ميوتيلس_جلب_سيسيون": "micloud.miutils.get_session",
    "ميكلاود_ميوتيلس_جلب_عشوائي_اجينت_يد": "micloud.miutils.get_random_agent_id",
    "ميكلاود_ميوتيلس_جلب_عشوائي_نص": "micloud.miutils.get_random_string",
    "ميكلاود_ميوتيلس_جين_سيجناتور": "micloud.miutils.gen_signature",
    "ميكلاود_ميوتيلس_جين_نونك": "micloud.miutils.gen_nonce",
    "ميكلاود_ميوتيلس_جين_ينك_سيجناتور": "micloud.miutils.gen_enc_signature",
    "ميكلاود_ميوتيلس_جينيرات_ينك_بارامس": "micloud.miutils.generate_enc_params",
    "ميكلاود_ميوتيلس_ديكريبت_رك_4": "micloud.miutils.decrypt_rc4",
    "ميكلاود_ميوتيلس_سيجنيد_نونك": "micloud.miutils.signed_nonce",
    "ميكلاود_ميوتيلس_ينكريبت_رك_4": "micloud.miutils.encrypt_rc4",
}

MICLOUD_CONSTS = {
    "ميكلاود_ميوتسبيك_ميوت_سبيك_BASE_URL": "micloud.miotspec.MiotSpec.BASE_URL",
}

IMPORT_MODULES = ['micloud', 'micloud.micloud', 'micloud.micloudexception', 'micloud.miotspec', 'micloud.miutils']
IMPORT_CHECK = r"(?<![\w.])(?:micloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MICLOUD_HELP = [
    "# micloud - مكتبة micloud للغة APL",
]

_MICLOUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _micloud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MICLOUD_CONSTS:
        return MICLOUD_CONSTS[word]
    if word in MICLOUD_FUNCS:
        return MICLOUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MICLOUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MICLOUD_TOKEN.sub(_micloud_replace, text)
