"""مولّد تلقائياً — مكتبة actions_python_core لـ APL.

مكتبة actions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية actions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACTIONS_PYTHON_CORE_FUNCS = {
    "اكتيونس_كور_كور_أضف_مسار": "actions.core.core.add_path",
    "اكتيونس_كور_كور_انوتاتيون_بروبيرتيس": "actions.core.core.AnnotationProperties",
    "اكتيونس_كور_كور_بدء_جمّع": "actions.core.core.start_group",
    "اكتيونس_كور_كور_جلب_بولين_ينبوت": "actions.core.core.get_boolean_input",
    "اكتيونس_كور_كور_جلب_حالة": "actions.core.core.get_state",
    "اكتيونس_كور_كور_جلب_مولتيلين_ينبوت": "actions.core.core.get_multiline_input",
    "اكتيونس_كور_كور_جلب_يد_توكين": "actions.core.core.get_id_token",
    "اكتيونس_كور_كور_جلب_ينبوت": "actions.core.core.get_input",
    "اكتيونس_كور_كور_جمّع": "actions.core.core.group",
    "اكتيونس_كور_كور_خطأ": "actions.core.core.error",
    "اكتيونس_كور_كور_ديبوج": "actions.core.core.debug",
    "اكتيونس_كور_كور_ساف_حالة": "actions.core.core.save_state",
    "اكتيونس_كور_كور_ضبط_اوتبوت": "actions.core.core.set_output",
    "اكتيونس_كور_كور_ضبط_سيكريت": "actions.core.core.set_secret",
    "اكتيونس_كور_كور_ضبط_فيليد": "actions.core.core.set_failed",
    "اكتيونس_كور_كور_ضبط_كوماند_يتشو": "actions.core.core.set_command_echo",
    "اكتيونس_كور_كور_معلومات": "actions.core.core.info",
    "اكتيونس_كور_كور_نهاية_جمّع": "actions.core.core.end_group",
    "اكتيونس_كور_كور_نوتيك": "actions.core.core.notice",
    "اكتيونس_كور_كور_هل_ديبوج": "actions.core.core.is_debug",
    "اكتيونس_كور_كور_وارنينج": "actions.core.core.warning",
    "اكتيونس_كور_كور_يكسبورت_فاريابل": "actions.core.core.export_variable",
    "اكتيونس_كور_كور_يكسيت_كود": "actions.core.core.ExitCode",
    "اكتيونس_كور_كور_ينبوت_خيارات": "actions.core.core.InputOptions",
    "اكتيونس_كور_كوماند_كوماند": "actions.core.command.Command",
    "اكتيونس_كور_كوماند_يسكاب_بروبيرتي": "actions.core.command.escape_property",
    "اكتيونس_كور_كوماند_يسكاب_بيانات": "actions.core.command.escape_data",
    "اكتيونس_كور_كوماند_يسوي": "actions.core.command.issue",
    "اكتيونس_كور_كوماند_يسوي_كوماند": "actions.core.command.issue_command",
    "اكتيونس_كور_مسار_وتيلس_إلى_بلاتفورم_مسار": "actions.core.path_utils.to_platform_path",
    "اكتيونس_كور_مسار_وتيلس_إلى_بوسيكس_مسار": "actions.core.path_utils.to_posix_path",
    "اكتيونس_كور_مسار_وتيلس_إلى_وين_32_مسار": "actions.core.path_utils.to_win32_path",
    "اكتيونس_كور_ملف_كوماند_بريبار_مفتاح_قيمة_ميساج": "actions.core.file_command.prepare_key_value_message",
    "اكتيونس_كور_ملف_كوماند_يسوي_ملف_كوماند": "actions.core.file_command.issue_file_command",
    "اكتيونس_كور_وتيلس_إلى_كوماند_بروبيرتيس": "actions.core.utils.to_command_properties",
    "اكتيونس_كور_وتيلس_إلى_كوماند_قيمة": "actions.core.utils.to_command_value",
    "اكتيونس_كور_ويدك_وتيلس_بيرير_اوث": "actions.core.oidc_utils.BearerAuth",
    "اكتيونس_كور_ويدك_وتيلس_بيرير_اوث_اوث_فلو": "actions.core.oidc_utils.BearerAuth.auth_flow",
    "اكتيونس_كور_ويدك_وتيلس_ويدك_كلينت": "actions.core.oidc_utils.OidcClient",
    "اكتيونس_كور_ويدك_وتيلس_ويدك_كلينت_جلب_يد_توكين": "actions.core.oidc_utils.OidcClient.get_id_token",
}

ACTIONS_PYTHON_CORE_CONSTS = {
    "اكتيونس_كور_كور_يكسيت_كود_سوكسيس": "actions.core.core.ExitCode.SUCCESS",
    "اكتيونس_كور_كور_يكسيت_كود_فيلور": "actions.core.core.ExitCode.FAILURE",
    "اكتيونس_كور_كوماند_CMD_نص": "actions.core.command.CMD_STRING",
}

IMPORT_MODULES = ['actions', 'actions.core.command', 'actions.core.core', 'actions.core.file_command', 'actions.core.oidc_utils', 'actions.core.path_utils', 'actions.core.summary', 'actions.core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:actions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACTIONS_PYTHON_CORE_HELP = [
    "# actions_python_core - مكتبة actions للغة APL",
]

_ACTIONS_PYTHON_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _actions_python_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACTIONS_PYTHON_CORE_CONSTS:
        return ACTIONS_PYTHON_CORE_CONSTS[word]
    if word in ACTIONS_PYTHON_CORE_FUNCS:
        return ACTIONS_PYTHON_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACTIONS_PYTHON_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACTIONS_PYTHON_CORE_TOKEN.sub(_actions_python_core_replace, text)
