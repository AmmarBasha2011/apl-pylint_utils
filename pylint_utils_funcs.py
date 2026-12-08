"""مولّد تلقائياً — مكتبة pylint_utils لـ APL.

مكتبة pylint_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylint_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLINT_UTILS_FUNCS = {
    "بيلينت_وتيلس_بيلينت_كومينت_سكانير_بي_لينت_كومينت_سكانير": "pylint_utils.pylint_comment_scanner.PyLintCommentScanner",
    "بيلينت_وتيلس_بيلينت_كومينت_سكانير_بي_لينت_كومينت_سكانير_إنشاء_ريبورت": "pylint_utils.pylint_comment_scanner.PyLintCommentScanner.create_report",
    "بيلينت_وتيلس_بيلينت_كومينت_سكانير_بي_لينت_كومينت_سكانير_اناليز_بيثون_فيليس_فور_بيلينت_كومينتس": "pylint_utils.pylint_comment_scanner.PyLintCommentScanner.analyze_python_files_for_pylint_comments",
    "بيلينت_وتيلس_سيمبل_تسجيل_سيمبل_تسجيل": "pylint_utils.simple_logging.SimpleLogging",
    "بيلينت_وتيلس_سيمبل_تسجيل_سيمبل_تسجيل_أضف_ستاندارد_ارجومينتس": "pylint_utils.simple_logging.SimpleLogging.add_standard_arguments",
    "بيلينت_وتيلس_سيمبل_تسجيل_سيمبل_تسجيل_تيرمينات_تسجيل": "pylint_utils.simple_logging.SimpleLogging.terminate_logging",
    "بيلينت_وتيلس_سيمبل_تسجيل_سيمبل_تسجيل_ينيتياليز_تسجيل": "pylint_utils.simple_logging.SimpleLogging.initialize_logging",
    "بيلينت_وتيلس_ملف_سكانير_ملف_سكانير": "pylint_utils.file_scanner.FileScanner",
    "بيلينت_وتيلس_ملف_سكانير_ملف_سكانير_أضف_ستاندارد_ارجومينتس": "pylint_utils.file_scanner.FileScanner.add_standard_arguments",
    "بيلينت_وتيلس_ملف_سكانير_ملف_سكانير_ديتيرمين_فيليس_إلى_سكان": "pylint_utils.file_scanner.FileScanner.determine_files_to_scan",
    "بيلينت_وتيلس_ملف_سكانير_ملف_سكانير_هاندل_قائمة_فيليس_يف_ارجومينت_بريسينت": "pylint_utils.file_scanner.FileScanner.handle_list_files_if_argument_present",
    "بيلينت_وتيلس_مين_بي_لينت_وتيلس": "pylint_utils.main.PyLintUtils",
    "بيلينت_وتيلس_مين_بي_لينت_وتيلس_مي_لينت": "pylint_utils.main.PyLintUtils.my_lint",
    "بيلينت_وتيلس_مين_بي_لينت_وتيلس_مين": "pylint_utils.main.PyLintUtils.main",
}

PYLINT_UTILS_CONSTS = {
}

IMPORT_MODULES = ['pylint_utils', 'pylint_utils.file_scanner', 'pylint_utils.main', 'pylint_utils.pylint_comment_scanner', 'pylint_utils.simple_logging']
IMPORT_CHECK = r"(?<![\w.])(?:pylint_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLINT_UTILS_HELP = [
    "# pylint_utils - مكتبة pylint_utils للغة APL",
]

_PYLINT_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylint_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLINT_UTILS_CONSTS:
        return PYLINT_UTILS_CONSTS[word]
    if word in PYLINT_UTILS_FUNCS:
        return PYLINT_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLINT_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLINT_UTILS_TOKEN.sub(_pylint_utils_replace, text)
