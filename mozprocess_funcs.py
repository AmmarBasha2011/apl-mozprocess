"""مولّد تلقائياً — مكتبة mozprocess لـ APL.

مكتبة mozprocess للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozprocess، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZPROCESS_FUNCS = {
    "موزبروسيس_بروسيسشاندلير_بروسيس_ريدير": "mozprocess.processhandler.ProcessReader",
    "موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_اربط": "mozprocess.processhandler.ProcessReader.join",
    "موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_بدء": "mozprocess.processhandler.ProcessReader.start",
    "موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_ديبوج": "mozprocess.processhandler.ProcessReader.debug",
    "موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_هل_اليف": "mozprocess.processhandler.ProcessReader.is_alive",
    "موزبروسيس_بروسيسشاندلير_بروسيس_ريدير_هل_ستيل_ريدينج": "mozprocess.processhandler.ProcessReader.is_still_reading",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير": "mozprocess.processhandler.ProcessHandler",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين": "mozprocess.processhandler.ProcessHandlerMixin",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_انتظار": "mozprocess.processhandler.ProcessHandlerMixin.wait",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_بروسيس_اوتبوت": "mozprocess.processhandler.ProcessHandlerMixin.processOutput",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_بول": "mozprocess.processhandler.ProcessHandlerMixin.poll",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_بيد_يكسيستس": "mozprocess.processhandler.ProcessHandlerMixin.pid_exists",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_تشيك_فور_ديتاتشيد": "mozprocess.processhandler.ProcessHandlerMixin.check_for_detached",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_ديبوج": "mozprocess.processhandler.ProcessHandlerMixin.debug",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_شغّل": "mozprocess.processhandler.ProcessHandlerMixin.run",
    "موزبروسيس_بروسيسشاندلير_بروسيس_هاندلير_ميكسين_كيل": "mozprocess.processhandler.ProcessHandlerMixin.kill",
    "موزبروسيس_بروسيسشاندلير_تدفق_اوتبوت": "mozprocess.processhandler.StreamOutput",
    "موزبروسيس_بروسيسشاندلير_ستور_اوتبوت": "mozprocess.processhandler.StoreOutput",
    "موزبروسيس_بروسيسشاندلير_سجل_اوتبوت": "mozprocess.processhandler.LogOutput",
    "موزبروسيس_بروسيسشاندلير_كالابل_قائمة": "mozprocess.processhandler.CallableList",
    "موزبروسيس_تيرميناتيون_تيرميناتيون_ريكويستيد": "mozprocess.termination.TerminationRequested",
    "موزبروسيس_تيرميناتيون_هاندل_تيرميناتيون": "mozprocess.termination.handle_termination",
    "موزبروسيس_موزبروسيس_شغّل_اند_انتظار": "mozprocess.mozprocess.run_and_wait",
}

MOZPROCESS_CONSTS = {
    "موزبروسيس_بروسيسشاندلير_ينتيرفال_بروسيس_ALIVE_CHECK": "mozprocess.processhandler.INTERVAL_PROCESS_ALIVE_CHECK",
    "موزبروسيس_ينتيرفال_بروسيس_ALIVE_CHECK": "mozprocess.INTERVAL_PROCESS_ALIVE_CHECK",
}

IMPORT_MODULES = ['mozprocess', 'mozprocess.mozprocess', 'mozprocess.processhandler', 'mozprocess.termination']
IMPORT_CHECK = r"(?<![\w.])(?:mozprocess)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZPROCESS_HELP = [
    "# mozprocess - مكتبة mozprocess للغة APL",
]

_MOZPROCESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozprocess_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZPROCESS_CONSTS:
        return MOZPROCESS_CONSTS[word]
    if word in MOZPROCESS_FUNCS:
        return MOZPROCESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZPROCESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZPROCESS_TOKEN.sub(_mozprocess_replace, text)
