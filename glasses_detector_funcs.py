"""مولّد تلقائياً — مكتبة glasses_detector لـ APL.

مكتبة glasses_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية glasses_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GLASSES_DETECTOR_FUNCS = {
    "جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير": "glasses_detector.bases.base_segmenter.BaseSegmenter",
    "جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير_بروسيس": "glasses_detector.bases.base_segmenter.BaseSegmenter.process",
    "جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير_بريديكت": "glasses_detector.bases.base_segmenter.BaseSegmenter.predict",
    "جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير_فوروارد": "glasses_detector.bases.base_segmenter.BaseSegmenter.forward",
    "جلاسيس_ديتيكتور_باسيس_أساس_كلاسيفير_أساس_كلاسيفير": "glasses_detector.bases.base_classifier.BaseClassifier",
    "جلاسيس_ديتيكتور_باسيس_أساس_كلاسيفير_أساس_كلاسيفير_بروسيس": "glasses_detector.bases.base_classifier.BaseClassifier.process",
    "جلاسيس_ديتيكتور_باسيس_أساس_كلاسيفير_أساس_كلاسيفير_بريديكت": "glasses_detector.bases.base_classifier.BaseClassifier.predict",
    "جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل": "glasses_detector.bases.base_model.BaseModel",
    "جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل_إنشاء_أساس_موديل": "glasses_detector.bases.base_model.BaseModel.create_base_model",
    "جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل_فوروارد": "glasses_detector.bases.base_model.BaseModel.forward",
    "جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل_قسّم_عند_كابيتالس": "glasses_detector.bases.base_model.BaseModel.split_at_capitals",
    "جلاسيس_ديتيكتور_سيجمينتيرس_انيجلاسيس_فراميس_سيجمينتير": "glasses_detector.segmenters.AnyglassesFramesSegmenter",
    "جلاسيس_ديتيكتور_سيجمينتيرس_جلاس_فراميس_سيجمينتير": "glasses_detector.segmenters.GlassFramesSegmenter",
    "جلاسيس_ديتيكتور_سيجمينتيرس_سونجلاسيس_فراميس_سيجمينتير": "glasses_detector.segmenters.SunglassesFramesSegmenter",
    "جلاسيس_ديتيكتور_سيجمينتيرس_فول_انيجلاسيس_سيجمينتير": "glasses_detector.segmenters.FullAnyglassesSegmenter",
    "جلاسيس_ديتيكتور_سيجمينتيرس_فول_جلاسيس_سيجمينتير": "glasses_detector.segmenters.FullGlassesSegmenter",
    "جلاسيس_ديتيكتور_سيجمينتيرس_فول_سونجلاسيس_سيجمينتير": "glasses_detector.segmenters.FullSunglassesSegmenter",
    "جلاسيس_ديتيكتور_سيجمينتيرس_فول_يجلاسيس_سيجمينتير": "glasses_detector.segmenters.FullEyeglassesSegmenter",
    "جلاسيس_ديتيكتور_سيجمينتيرس_يجلاسيس_فراميس_سيجمينتير": "glasses_detector.segmenters.EyeglassesFramesSegmenter",
    "جلاسيس_ديتيكتور_كلاسيفيرس_انيجلاسيس_كلاسيفير": "glasses_detector.classifiers.AnyglassesClassifier",
    "جلاسيس_ديتيكتور_كلاسيفيرس_انيجلاسيس_كلاسيفير_فوروارد": "glasses_detector.classifiers.AnyglassesClassifier.forward",
    "جلاسيس_ديتيكتور_كلاسيفيرس_سونجلاسيس_كلاسيفير": "glasses_detector.classifiers.SunglassesClassifier",
    "جلاسيس_ديتيكتور_كلاسيفيرس_يجلاسيس_كلاسيفير": "glasses_detector.classifiers.EyeglassesClassifier",
    "جلاسيس_ديتيكتور_موديلس_تيني_بيناري_سيجمينتير_تيني_بيناري_سيجمينتير": "glasses_detector.models.tiny_binary_segmenter.TinyBinarySegmenter",
    "جلاسيس_ديتيكتور_موديلس_تيني_بيناري_سيجمينتير_تيني_بيناري_سيجمينتير_فوروارد": "glasses_detector.models.tiny_binary_segmenter.TinyBinarySegmenter.forward",
    "جلاسيس_ديتيكتور_موديلس_تيني_بيناري_سيجمينتير_تيني_بيناري_سيجمينتير_هي_ثير": "glasses_detector.models.tiny_binary_segmenter.TinyBinarySegmenter.hi_there",
    "جلاسيس_ديتيكتور_موديلس_تيني_بيناري_كلاسيفير_تيني_بيناري_كلاسيفير": "glasses_detector.models.tiny_binary_classifier.TinyBinaryClassifier",
    "جلاسيس_ديتيكتور_موديلس_تيني_بيناري_كلاسيفير_تيني_بيناري_كلاسيفير_فوروارد": "glasses_detector.models.tiny_binary_classifier.TinyBinaryClassifier.forward",
}

GLASSES_DETECTOR_CONSTS = {
}

IMPORT_MODULES = ['glasses_detector', 'glasses_detector.bases.base_classifier', 'glasses_detector.bases.base_model', 'glasses_detector.bases.base_segmenter', 'glasses_detector.classifiers', 'glasses_detector.models.tiny_binary_classifier', 'glasses_detector.models.tiny_binary_segmenter', 'glasses_detector.segmenters']
IMPORT_CHECK = r"(?<![\w.])(?:glasses_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GLASSES_DETECTOR_HELP = [
    "# glasses_detector - مكتبة glasses_detector للغة APL",
]

_GLASSES_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _glasses_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GLASSES_DETECTOR_CONSTS:
        return GLASSES_DETECTOR_CONSTS[word]
    if word in GLASSES_DETECTOR_FUNCS:
        return GLASSES_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GLASSES_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GLASSES_DETECTOR_TOKEN.sub(_glasses_detector_replace, text)
