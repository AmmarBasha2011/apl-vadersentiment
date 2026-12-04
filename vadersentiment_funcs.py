"""مولّد تلقائياً — مكتبة vadersentiment لـ APL.

مكتبة vaderSentiment للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vaderSentiment، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VADERSENTIMENT_FUNCS = {
    "فادير_سينتيمينت_فادير_سينتيمينت_الكاب_ديفيرينتيال": "vaderSentiment.vaderSentiment.allcap_differential",
    "فادير_سينتيمينت_فادير_سينتيمينت_سكالار_ينك_ديك": "vaderSentiment.vaderSentiment.scalar_inc_dec",
    "فادير_سينتيمينت_فادير_سينتيمينت_سينتي_نص": "vaderSentiment.vaderSentiment.SentiText",
    "فادير_سينتيمينت_فادير_سينتيمينت_سينتيمينت_ينتينسيتي_اناليزير": "vaderSentiment.vaderSentiment.SentimentIntensityAnalyzer",
    "فادير_سينتيمينت_فادير_سينتيمينت_سينتيمينت_ينتينسيتي_اناليزير_بولاريتي_سكوريس": "vaderSentiment.vaderSentiment.SentimentIntensityAnalyzer.polarity_scores",
    "فادير_سينتيمينت_فادير_سينتيمينت_سينتيمينت_ينتينسيتي_اناليزير_سكور_فالينك": "vaderSentiment.vaderSentiment.SentimentIntensityAnalyzer.score_valence",
    "فادير_سينتيمينت_فادير_سينتيمينت_سينتيمينت_ينتينسيتي_اناليزير_سينتيمينت_فالينك": "vaderSentiment.vaderSentiment.SentimentIntensityAnalyzer.sentiment_valence",
    "فادير_سينتيمينت_فادير_سينتيمينت_سينتيمينت_ينتينسيتي_اناليزير_ماك_ليكس_قاموس": "vaderSentiment.vaderSentiment.SentimentIntensityAnalyzer.make_lex_dict",
    "فادير_سينتيمينت_فادير_سينتيمينت_سينتيمينت_ينتينسيتي_اناليزير_ماك_يموجي_قاموس": "vaderSentiment.vaderSentiment.SentimentIntensityAnalyzer.make_emoji_dict",
    "فادير_سينتيمينت_فادير_سينتيمينت_نورماليز": "vaderSentiment.vaderSentiment.normalize",
    "فادير_سينتيمينت_فادير_سينتيمينت_نيجاتيد": "vaderSentiment.vaderSentiment.negated",
}

VADERSENTIMENT_CONSTS = {
    "فادير_سينتيمينت_فادير_سينتيمينت_B_DECR": "vaderSentiment.vaderSentiment.B_DECR",
    "فادير_سينتيمينت_فادير_سينتيمينت_B_INCR": "vaderSentiment.vaderSentiment.B_INCR",
    "فادير_سينتيمينت_فادير_سينتيمينت_C_INCR": "vaderSentiment.vaderSentiment.C_INCR",
    "فادير_سينتيمينت_فادير_سينتيمينت_N_سكالار": "vaderSentiment.vaderSentiment.N_SCALAR",
}

IMPORT_MODULES = ['vaderSentiment', 'vaderSentiment.vaderSentiment']
IMPORT_CHECK = r"(?<![\w.])(?:vaderSentiment)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VADERSENTIMENT_HELP = [
    "# vadersentiment - مكتبة vaderSentiment للغة APL",
]

_VADERSENTIMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vadersentiment_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VADERSENTIMENT_CONSTS:
        return VADERSENTIMENT_CONSTS[word]
    if word in VADERSENTIMENT_FUNCS:
        return VADERSENTIMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VADERSENTIMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VADERSENTIMENT_TOKEN.sub(_vadersentiment_replace, text)
