"""مولّد تلقائياً — مكتبة tbparse لـ APL.

مكتبة tbparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tbparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TBPARSE_FUNCS = {
    "تبارس_تينسورفلو_ستوب_تينسور_وتيل_ماك_نداري": "tbparse.tensorflow_stub.tensor_util.make_ndarray",
    "تبارس_سوماري_ريدير_سوماري_ريدير": "tbparse.summary_reader.SummaryReader",
    "تبارس_سوماري_ريدير_سوماري_ريدير_بوكيتس_إلى_هيستوجرام_قاموس": "tbparse.summary_reader.SummaryReader.buckets_to_histogram_dict",
    "تبارس_سوماري_ريدير_سوماري_ريدير_تينسور_إلى_اوديو": "tbparse.summary_reader.SummaryReader.tensor_to_audio",
    "تبارس_سوماري_ريدير_سوماري_ريدير_تينسور_إلى_هيستوجرام": "tbparse.summary_reader.SummaryReader.tensor_to_histogram",
    "تبارس_سوماري_ريدير_سوماري_ريدير_تينسور_إلى_يماج": "tbparse.summary_reader.SummaryReader.tensor_to_image",
    "تبارس_سوماري_ريدير_سوماري_ريدير_جلب_تاجس": "tbparse.summary_reader.SummaryReader.get_tags",
    "تبارس_سوماري_ريدير_سوماري_ريدير_جلب_راو_تاجس": "tbparse.summary_reader.SummaryReader.get_raw_tags",
    "تبارس_سوماري_ريدير_سوماري_ريدير_جلب_راو_يفينتس": "tbparse.summary_reader.SummaryReader.get_raw_events",
    "تبارس_سوماري_ريدير_سوماري_ريدير_جلب_يفينتس": "tbparse.summary_reader.SummaryReader.get_events",
    "تبارس_سوماري_ريدير_سوماري_ريدير_هيستوجرام_إلى_بدف": "tbparse.summary_reader.SummaryReader.histogram_to_pdf",
    "تبارس_سوماري_ريدير_سوماري_ريدير_هيستوجرام_إلى_بينس": "tbparse.summary_reader.SummaryReader.histogram_to_bins",
    "تبارس_سوماري_ريدير_سوماري_ريدير_هيستوجرام_إلى_كدف": "tbparse.summary_reader.SummaryReader.histogram_to_cdf",
}

TBPARSE_CONSTS = {
    "تبارس_سوماري_ريدير_AUDIO": "tbparse.summary_reader.AUDIO",
    "تبارس_سوماري_ريدير_TEXT": "tbparse.summary_reader.TEXT",
    "تبارس_سوماري_ريدير_تينسورس": "tbparse.summary_reader.TENSORS",
    "تبارس_سوماري_ريدير_سكالارس": "tbparse.summary_reader.SCALARS",
    "تبارس_سوماري_ريدير_كومبريسيد_هيستوجرامس": "tbparse.summary_reader.COMPRESSED_HISTOGRAMS",
    "تبارس_سوماري_ريدير_هبارامس": "tbparse.summary_reader.HPARAMS",
    "تبارس_سوماري_ريدير_هيستوجرامس": "tbparse.summary_reader.HISTOGRAMS",
    "تبارس_سوماري_ريدير_يماجيس": "tbparse.summary_reader.IMAGES",
    "تبارس_فيرسيون_فيرسيون": "tbparse.version.VERSION",
}

IMPORT_MODULES = ['tbparse', 'tbparse.summary_reader', 'tbparse.tensorflow_stub.tensor_util', 'tbparse.version']
IMPORT_CHECK = r"(?<![\w.])(?:tbparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TBPARSE_HELP = [
    "# tbparse - مكتبة tbparse للغة APL",
]

_TBPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tbparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TBPARSE_CONSTS:
        return TBPARSE_CONSTS[word]
    if word in TBPARSE_FUNCS:
        return TBPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TBPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TBPARSE_TOKEN.sub(_tbparse_replace, text)
