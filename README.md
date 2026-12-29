Last updated: 2026-12-14

# مكتبة supadata للغة APL

مكتبة supadata للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `supadata`.

## التثبيت

```
عمار مكتبة تحميل supadata
```

أو من داخل مشروعك:

```apl
استورد supadata
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `supadata`، فلازم تكون متسطبة:

```
pip install supadata
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 41، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوباداتا_أنواع_باتش_إحصاءات` | `supadata.types.BatchStats` | دالة |
| `سوباداتا_أنواع_باتش_جوب` | `supadata.types.BatchJob` | دالة |
| `سوباداتا_أنواع_باتش_ريسولتس` | `supadata.types.BatchResults` | دالة |
| `سوباداتا_أنواع_باتش_نتيجة_عنصر` | `supadata.types.BatchResultItem` | دالة |
| `سوباداتا_أنواع_ترانسكريبت` | `supadata.types.Transcript` | دالة |
| `سوباداتا_أنواع_ترانسكريبت_مقطع` | `supadata.types.TranscriptChunk` | دالة |
| `سوباداتا_أنواع_ترانسلاتيد_ترانسكريبت` | `supadata.types.TranslatedTranscript` | دالة |
| `سوباداتا_أنواع_سكراب` | `supadata.types.Scrape` | دالة |
| `سوباداتا_أنواع_صفّي_قاموس_فور_داتاكلاس` | `supadata.types.filter_dict_for_dataclass` | دالة |
| `سوباداتا_أنواع_طبّق` | `supadata.types.Map` | دالة |
| `سوباداتا_أنواع_فيديو_يدس` | `supadata.types.VideoIds` | دالة |
| `سوباداتا_أنواع_كراول_باج` | `supadata.types.CrawlPage` | دالة |
| `سوباداتا_أنواع_كراول_جوب` | `supadata.types.CrawlJob` | دالة |
| `سوباداتا_أنواع_كراول_ريسبونس` | `supadata.types.CrawlResponse` | دالة |
| `سوباداتا_أنواع_ميتاداتا` | `supadata.types.Metadata` | دالة |
| `سوباداتا_أنواع_ميتاداتا_إحصاءات` | `supadata.types.MetadataStats` | دالة |
| `سوباداتا_أنواع_ميتاداتا_اوثور` | `supadata.types.MetadataAuthor` | دالة |
| `سوباداتا_أنواع_ميتاداتا_فيديو_معلومات` | `supadata.types.MetadataVideoInfo` | دالة |
| `سوباداتا_أنواع_ميتاداتا_كاراوسيل_عنصر` | `supadata.types.MetadataCarouselItem` | دالة |
| `سوباداتا_أنواع_ميتاداتا_ميديا` | `supadata.types.MetadataMedia` | دالة |
| `سوباداتا_أنواع_ميتاداتا_يماج_معلومات` | `supadata.types.MetadataImageInfo` | دالة |
| `سوباداتا_أنواع_ياوتوب_بليليست` | `supadata.types.YoutubePlaylist` | دالة |
| `سوباداتا_أنواع_ياوتوب_تشانيل` | `supadata.types.YoutubeChannel` | دالة |
| `سوباداتا_أنواع_ياوتوب_تشانيل_أساس_قاموس` | `supadata.types.YoutubeChannelBaseDict` | دالة |
| `سوباداتا_أنواع_ياوتوب_سيرتش_ريسبونس` | `supadata.types.YoutubeSearchResponse` | دالة |
| `سوباداتا_أنواع_ياوتوب_سيرتش_نتيجة` | `supadata.types.YoutubeSearchResult` | دالة |
| `سوباداتا_أنواع_ياوتوب_فيديو` | `supadata.types.YoutubeVideo` | دالة |
| `سوباداتا_أنواع_يكستراكت_جوب` | `supadata.types.ExtractJob` | دالة |
| `سوباداتا_أنواع_يكستراكت_نتيجة` | `supadata.types.ExtractResult` | دالة |
| `سوباداتا_كلينت_سوباداتا` | `supadata.client.Supadata` | دالة |
| `سوباداتا_كلينت_سوباداتا_ترانسكريبت` | `supadata.client.Supadata.transcript` | دالة |
| `سوباداتا_كلينت_سوباداتا_ميتاداتا` | `supadata.client.Supadata.metadata` | دالة |
| `سوباداتا_ويب_ويب` | `supadata.web.Web` | دالة |
| `سوباداتا_ويب_ويب_جلب_كراول_ريسولتس` | `supadata.web.Web.get_crawl_results` | دالة |
| `سوباداتا_ويب_ويب_سكراب` | `supadata.web.Web.scrape` | دالة |
| `سوباداتا_ويب_ويب_طبّق` | `supadata.web.Web.map` | دالة |
| `سوباداتا_ويب_ويب_كراول` | `supadata.web.Web.crawl` | دالة |
| `سوباداتا_ياوتوب_ياو_توب` | `supadata.youtube.YouTube` | دالة |
| `سوباداتا_ياوتوب_ياو_توب_ترانسلات` | `supadata.youtube.YouTube.translate` | دالة |
| `سوباداتا_ياوتوب_ياو_توب_سيرتش` | `supadata.youtube.YouTube.search` | دالة |
| `سوباداتا_يرورس_سوباداتا_خطأ` | `supadata.errors.SupadataError` | دالة |
