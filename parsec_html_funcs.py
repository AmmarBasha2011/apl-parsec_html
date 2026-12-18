"""مولّد تلقائياً — مكتبة parsec_html لـ APL.

مكتبة parsec_html للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parsec_html، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARSEC_HTML_FUNCS = {
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير": "parsec_html.HTMLParser",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_أي_كس_مطابقات": "parsec_html.HTMLParser.any_css_matches",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_إنشاء_نود": "parsec_html.HTMLParser.create_node",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_تاجس": "parsec_html.HTMLParser.tags",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_ستريب_تاجس": "parsec_html.HTMLParser.strip_tags",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_سطر_كول": "parsec_html.HTMLParser.line_col",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_كس": "parsec_html.HTMLParser.css",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_كس_أول": "parsec_html.HTMLParser.css_first",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_كس_مطابقات": "parsec_html.HTMLParser.css_matches",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_كسباث": "parsec_html.HTMLParser.xpath",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_ميرج_نص_نوديس": "parsec_html.HTMLParser.merge_text_nodes",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_نص": "parsec_html.HTMLParser.text",
    "بارسيك_إتش_تي_إم_إل_HTML_بارسير_ونوراب_تاجس": "parsec_html.HTMLParser.unwrap_tags",
    "بارسيك_إتش_تي_إم_إل_X_مسار_خطأ": "parsec_html.XPathError",
    "بارسيك_إتش_تي_إم_إل_اتريبوتيس": "parsec_html.Attributes",
    "بارسيك_إتش_تي_إم_إل_اتريبوتيس_جلب": "parsec_html.Attributes.get",
    "بارسيك_إتش_تي_إم_إل_اتريبوتيس_سجيت": "parsec_html.Attributes.sget",
    "بارسيك_إتش_تي_إم_إل_اتريبوتيس_عناصر": "parsec_html.Attributes.items",
    "بارسيك_إتش_تي_إم_إل_اتريبوتيس_قيم": "parsec_html.Attributes.values",
    "بارسيك_إتش_تي_إم_إل_اتريبوتيس_مفاتيح": "parsec_html.Attributes.keys",
    "بارسيك_إتش_تي_إم_إل_بارس_خطأ": "parsec_html.ParseError",
    "بارسيك_إتش_تي_إم_إل_بارسيك_هتمل_ينكودينج_فور_لغة": "parsec_html.parsec_html.encoding_for_locale",
    "بارسيك_إتش_تي_إم_إل_تدفق_بارسير": "parsec_html.StreamParser",
    "بارسيك_إتش_تي_إم_إل_تدفق_بارسير_أغلق": "parsec_html.StreamParser.close",
    "بارسيك_إتش_تي_إم_إل_تدفق_بارسير_فيد": "parsec_html.StreamParser.feed",
    "بارسيك_إتش_تي_إم_إل_سيليكتور_خطأ": "parsec_html.SelectorError",
    "بارسيك_إتش_تي_إم_إل_نود": "parsec_html.Node",
    "بارسيك_إتش_تي_إم_إل_نود_أدرج_بعد": "parsec_html.Node.insert_after",
    "بارسيك_إتش_تي_إم_إل_نود_أدرج_تشيلد": "parsec_html.Node.insert_child",
    "بارسيك_إتش_تي_إم_إل_نود_أدرج_قبل": "parsec_html.Node.insert_before",
    "بارسيك_إتش_تي_إم_إل_نود_أي_كس_مطابقات": "parsec_html.Node.any_css_matches",
    "بارسيك_إتش_تي_إم_إل_نود_اتريبوت_مدى": "parsec_html.Node.attribute_range",
    "بارسيك_إتش_تي_إم_إل_نود_احذف": "parsec_html.Node.remove",
    "بارسيك_إتش_تي_إم_إل_نود_ترافيرس": "parsec_html.Node.traverse",
    "بارسيك_إتش_تي_إم_إل_نود_تكرار": "parsec_html.Node.iter",
    "بارسيك_إتش_تي_إم_إل_نود_ديكومبوس": "parsec_html.Node.decompose",
    "بارسيك_إتش_تي_إم_إل_نود_ريبلاك_ويث": "parsec_html.Node.replace_with",
    "بارسيك_إتش_تي_إم_إل_نود_ستريب_تاجس": "parsec_html.Node.strip_tags",
    "بارسيك_إتش_تي_إم_إل_نود_كس": "parsec_html.Node.css",
    "بارسيك_إتش_تي_إم_إل_نود_كس_أول": "parsec_html.Node.css_first",
    "بارسيك_إتش_تي_إم_إل_نود_كس_مطابقات": "parsec_html.Node.css_matches",
    "بارسيك_إتش_تي_إم_إل_نود_كسباث": "parsec_html.Node.xpath",
    "بارسيك_إتش_تي_إم_إل_نود_ميرج_نص_نوديس": "parsec_html.Node.merge_text_nodes",
    "بارسيك_إتش_تي_إم_إل_نود_نص": "parsec_html.Node.text",
    "بارسيك_إتش_تي_إم_إل_نود_ونوراب": "parsec_html.Node.unwrap",
    "بارسيك_إتش_تي_إم_إل_نود_ونوراب_تاجس": "parsec_html.Node.unwrap_tags",
}

PARSEC_HTML_CONSTS = {
}

IMPORT_MODULES = ['parsec_html', 'parsec_html.parsec_html']
IMPORT_CHECK = r"(?<![\w.])(?:parsec_html)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARSEC_HTML_HELP = [
    "# parsec_html - مكتبة parsec_html للغة APL",
]

_PARSEC_HTML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parsec_html_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARSEC_HTML_CONSTS:
        return PARSEC_HTML_CONSTS[word]
    if word in PARSEC_HTML_FUNCS:
        return PARSEC_HTML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARSEC_HTML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARSEC_HTML_TOKEN.sub(_parsec_html_replace, text)
