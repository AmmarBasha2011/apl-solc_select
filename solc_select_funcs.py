"""مولّد تلقائياً — مكتبة solc_select لـ APL.

مكتبة solc_select للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية solc_select، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOLC_SELECT_FUNCS = {
    "سولك_سيليكت_سولك_سيليكت_ارتيفاكت_مسار": "solc_select.solc_select.artifact_path",
    "سولك_سيليكت_سولك_سيليكت_تشيك_يمولاتيون_افيلابل": "solc_select.solc_select.check_emulation_available",
    "سولك_سيليكت_سولك_سيليكت_جلب_افيلابل_فيرسيونس": "solc_select.solc_select.get_available_versions",
    "سولك_سيليكت_سولك_سيليكت_جلب_سوليديتيلانج_تشيكسومس": "solc_select.solc_select.get_soliditylang_checksums",
    "سولك_سيليكت_سولك_سيليكت_جلب_لاتيست_ريليس": "solc_select.solc_select.get_latest_release",
    "سولك_سيليكت_سولك_سيليكت_جلب_ورل": "solc_select.solc_select.get_url",
    "سولك_سيليكت_سولك_سيليكت_جلب_يمولاتيون_بريفيكس": "solc_select.solc_select.get_emulation_prefix",
    "سولك_سيليكت_سولك_سيليكت_جلب_ينستالابل_فيرسيونس": "solc_select.solc_select.get_installable_versions",
    "سولك_سيليكت_سولك_سيليكت_سوليديتيلانج_بلاتفورم": "solc_select.solc_select.soliditylang_platform",
    "سولك_سيليكت_سولك_سيليكت_سويتش_جلوبال_فيرسيون": "solc_select.solc_select.switch_global_version",
    "سولك_سيليكت_سولك_سيليكت_فاليد_فيرسيون": "solc_select.solc_select.valid_version",
    "سولك_سيليكت_سولك_سيليكت_فاليد_ينستال_ارج": "solc_select.solc_select.valid_install_arg",
    "سولك_سيليكت_سولك_سيليكت_فيريفي_تشيكسوم": "solc_select.solc_select.verify_checksum",
    "سولك_سيليكت_سولك_سيليكت_كورينت_فيرسيون": "solc_select.solc_select.current_version",
    "سولك_سيليكت_سولك_سيليكت_هالت_ولد_ارتشيتيكتور": "solc_select.solc_select.halt_old_architecture",
    "سولك_سيليكت_سولك_سيليكت_هالت_ينكومباتيبل_سيستيم": "solc_select.solc_select.halt_incompatible_system",
    "سولك_سيليكت_سولك_سيليكت_هل_الوي_ارتش_64_فيرسيون": "solc_select.solc_select.is_alloy_aarch64_version",
    "سولك_سيليكت_سولك_سيليكت_هل_لينوكس_0818": "solc_select.solc_select.is_linux_0818",
    "سولك_سيليكت_سولك_سيليكت_هل_ولدير_لينوكس": "solc_select.solc_select.is_older_linux",
    "سولك_سيليكت_سولك_سيليكت_هل_ولدير_نوافذ": "solc_select.solc_select.is_older_windows",
    "سولك_سيليكت_سولك_سيليكت_وارن_اباوت_ارم_64": "solc_select.solc_select.warn_about_arm64",
    "سولك_سيليكت_سولك_سيليكت_وبجراد_ارتشيتيكتور": "solc_select.solc_select.upgrade_architecture",
    "سولك_سيليكت_سولك_سيليكت_ينستال_ارتيفاكتس": "solc_select.solc_select.install_artifacts",
    "سولك_سيليكت_سولك_سيليكت_ينستاليد_فيرسيونس": "solc_select.solc_select.installed_versions",
    "سولك_سيليكت_وتيلس_إنشاء_هتب_سيسيون": "solc_select.utils.create_http_session",
    "سولك_سيليكت_وتيلس_جلب_ارتش": "solc_select.utils.get_arch",
    "سولك_سيليكت_وتيلس_رتّب_فيرسيونس": "solc_select.utils.sort_versions",
    "سولك_سيليكت_وتيلس_ماك_بيناري_هل_ناتيف": "solc_select.utils.mac_binary_is_native",
    "سولك_سيليكت_وتيلس_ماك_بيناري_هل_ونيفيرسال": "solc_select.utils.mac_binary_is_universal",
    "سولك_سيليكت_وتيلس_ماك_كان_شغّل_ينتيل_بيناريس": "solc_select.utils.mac_can_run_intel_binaries",
}

SOLC_SELECT_CONSTS = {
    "سولك_سيليكت_سولك_سيليكت_ALLOY_ARM64_MAX_فيرسيون": "solc_select.solc_select.ALLOY_ARM64_MAX_VERSION",
    "سولك_سيليكت_سولك_سيليكت_ALLOY_ARM64_MIN_فيرسيون": "solc_select.solc_select.ALLOY_ARM64_MIN_VERSION",
    "سولك_سيليكت_سولك_سيليكت_ALLOY_SOLC_JSON": "solc_select.solc_select.ALLOY_SOLC_JSON",
    "سولك_سيليكت_سولك_سيليكت_ALLOY_SOLC_ارتيفاكتس": "solc_select.solc_select.ALLOY_SOLC_ARTIFACTS",
    "سولك_سيليكت_سولك_سيليكت_LINUX_AMD64": "solc_select.solc_select.LINUX_AMD64",
    "سولك_سيليكت_سولك_سيليكت_كريتيك_SOLC_JSON": "solc_select.solc_select.CRYTIC_SOLC_JSON",
    "سولك_سيليكت_سولك_سيليكت_كريتيك_SOLC_ارتيفاكتس": "solc_select.solc_select.CRYTIC_SOLC_ARTIFACTS",
    "سولك_سيليكت_سولك_سيليكت_ماكوسكس_AMD64": "solc_select.solc_select.MACOSX_AMD64",
    "سولك_سيليكت_سولك_سيليكت_نوافذ_AMD64": "solc_select.solc_select.WINDOWS_AMD64",
    "سولك_سيليكت_كونستانتس_ALLOY_ARM64_MAX_فيرسيون": "solc_select.constants.ALLOY_ARM64_MAX_VERSION",
    "سولك_سيليكت_كونستانتس_ALLOY_ARM64_MIN_فيرسيون": "solc_select.constants.ALLOY_ARM64_MIN_VERSION",
    "سولك_سيليكت_كونستانتس_ALLOY_SOLC_JSON": "solc_select.constants.ALLOY_SOLC_JSON",
    "سولك_سيليكت_كونستانتس_ALLOY_SOLC_ارتيفاكتس": "solc_select.constants.ALLOY_SOLC_ARTIFACTS",
    "سولك_سيليكت_كونستانتس_LINUX_AMD64": "solc_select.constants.LINUX_AMD64",
    "سولك_سيليكت_كونستانتس_SHOW_فيرسيونس": "solc_select.constants.SHOW_VERSIONS",
    "سولك_سيليكت_كونستانتس_USE_فيرسيون": "solc_select.constants.USE_VERSION",
    "سولك_سيليكت_كونستانتس_كريتيك_SOLC_JSON": "solc_select.constants.CRYTIC_SOLC_JSON",
    "سولك_سيليكت_كونستانتس_كريتيك_SOLC_ارتيفاكتس": "solc_select.constants.CRYTIC_SOLC_ARTIFACTS",
    "سولك_سيليكت_كونستانتس_ماكوسكس_AMD64": "solc_select.constants.MACOSX_AMD64",
    "سولك_سيليكت_كونستانتس_نوافذ_AMD64": "solc_select.constants.WINDOWS_AMD64",
    "سولك_سيليكت_كونستانتس_وبجراد": "solc_select.constants.UPGRADE",
    "سولك_سيليكت_كونستانتس_ينستال_فيرسيونس": "solc_select.constants.INSTALL_VERSIONS",
}

IMPORT_MODULES = ['solc_select', 'solc_select.constants', 'solc_select.solc_select', 'solc_select.utils']
IMPORT_CHECK = r"(?<![\w.])(?:solc_select)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOLC_SELECT_HELP = [
    "# solc_select - مكتبة solc_select للغة APL",
]

_SOLC_SELECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _solc_select_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOLC_SELECT_CONSTS:
        return SOLC_SELECT_CONSTS[word]
    if word in SOLC_SELECT_FUNCS:
        return SOLC_SELECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOLC_SELECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOLC_SELECT_TOKEN.sub(_solc_select_replace, text)
