"""مولّد تلقائياً — مكتبة supadata لـ APL.

مكتبة supadata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية supadata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUPADATA_FUNCS = {
    "سوباداتا_أنواع_باتش_إحصاءات": "supadata.types.BatchStats",
    "سوباداتا_أنواع_باتش_جوب": "supadata.types.BatchJob",
    "سوباداتا_أنواع_باتش_ريسولتس": "supadata.types.BatchResults",
    "سوباداتا_أنواع_باتش_نتيجة_عنصر": "supadata.types.BatchResultItem",
    "سوباداتا_أنواع_ترانسكريبت": "supadata.types.Transcript",
    "سوباداتا_أنواع_ترانسكريبت_مقطع": "supadata.types.TranscriptChunk",
    "سوباداتا_أنواع_ترانسلاتيد_ترانسكريبت": "supadata.types.TranslatedTranscript",
    "سوباداتا_أنواع_سكراب": "supadata.types.Scrape",
    "سوباداتا_أنواع_صفّي_قاموس_فور_داتاكلاس": "supadata.types.filter_dict_for_dataclass",
    "سوباداتا_أنواع_طبّق": "supadata.types.Map",
    "سوباداتا_أنواع_فيديو_يدس": "supadata.types.VideoIds",
    "سوباداتا_أنواع_كراول_باج": "supadata.types.CrawlPage",
    "سوباداتا_أنواع_كراول_جوب": "supadata.types.CrawlJob",
    "سوباداتا_أنواع_كراول_ريسبونس": "supadata.types.CrawlResponse",
    "سوباداتا_أنواع_ميتاداتا": "supadata.types.Metadata",
    "سوباداتا_أنواع_ميتاداتا_إحصاءات": "supadata.types.MetadataStats",
    "سوباداتا_أنواع_ميتاداتا_اوثور": "supadata.types.MetadataAuthor",
    "سوباداتا_أنواع_ميتاداتا_فيديو_معلومات": "supadata.types.MetadataVideoInfo",
    "سوباداتا_أنواع_ميتاداتا_كاراوسيل_عنصر": "supadata.types.MetadataCarouselItem",
    "سوباداتا_أنواع_ميتاداتا_ميديا": "supadata.types.MetadataMedia",
    "سوباداتا_أنواع_ميتاداتا_يماج_معلومات": "supadata.types.MetadataImageInfo",
    "سوباداتا_أنواع_ياوتوب_بليليست": "supadata.types.YoutubePlaylist",
    "سوباداتا_أنواع_ياوتوب_تشانيل": "supadata.types.YoutubeChannel",
    "سوباداتا_أنواع_ياوتوب_تشانيل_أساس_قاموس": "supadata.types.YoutubeChannelBaseDict",
    "سوباداتا_أنواع_ياوتوب_سيرتش_ريسبونس": "supadata.types.YoutubeSearchResponse",
    "سوباداتا_أنواع_ياوتوب_سيرتش_نتيجة": "supadata.types.YoutubeSearchResult",
    "سوباداتا_أنواع_ياوتوب_فيديو": "supadata.types.YoutubeVideo",
    "سوباداتا_أنواع_يكستراكت_جوب": "supadata.types.ExtractJob",
    "سوباداتا_أنواع_يكستراكت_نتيجة": "supadata.types.ExtractResult",
    "سوباداتا_كلينت_سوباداتا": "supadata.client.Supadata",
    "سوباداتا_كلينت_سوباداتا_ترانسكريبت": "supadata.client.Supadata.transcript",
    "سوباداتا_كلينت_سوباداتا_ميتاداتا": "supadata.client.Supadata.metadata",
    "سوباداتا_ويب_ويب": "supadata.web.Web",
    "سوباداتا_ويب_ويب_جلب_كراول_ريسولتس": "supadata.web.Web.get_crawl_results",
    "سوباداتا_ويب_ويب_سكراب": "supadata.web.Web.scrape",
    "سوباداتا_ويب_ويب_طبّق": "supadata.web.Web.map",
    "سوباداتا_ويب_ويب_كراول": "supadata.web.Web.crawl",
    "سوباداتا_ياوتوب_ياو_توب": "supadata.youtube.YouTube",
    "سوباداتا_ياوتوب_ياو_توب_ترانسلات": "supadata.youtube.YouTube.translate",
    "سوباداتا_ياوتوب_ياو_توب_سيرتش": "supadata.youtube.YouTube.search",
    "سوباداتا_يرورس_سوباداتا_خطأ": "supadata.errors.SupadataError",
}

SUPADATA_CONSTS = {
}

IMPORT_MODULES = ['supadata', 'supadata.client', 'supadata.errors', 'supadata.types', 'supadata.web', 'supadata.youtube']
IMPORT_CHECK = r"(?<![\w.])(?:supadata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUPADATA_HELP = [
    "# supadata - مكتبة supadata للغة APL",
]

_SUPADATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _supadata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUPADATA_CONSTS:
        return SUPADATA_CONSTS[word]
    if word in SUPADATA_FUNCS:
        return SUPADATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUPADATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUPADATA_TOKEN.sub(_supadata_replace, text)
