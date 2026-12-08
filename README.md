# مكتبة glasses_detector للغة APL

مكتبة glasses_detector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `glasses_detector`.

## التثبيت

```
عمار مكتبة تحميل glasses_detector
```

أو من داخل مشروعك:

```apl
استورد glasses_detector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `glasses_detector`، فلازم تكون متسطبة:

```
pip install glasses-detector
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير` | `glasses_detector.bases.base_segmenter.BaseSegmenter` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير_بروسيس` | `glasses_detector.bases.base_segmenter.BaseSegmenter.process` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير_بريديكت` | `glasses_detector.bases.base_segmenter.BaseSegmenter.predict` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_سيجمينتير_أساس_سيجمينتير_فوروارد` | `glasses_detector.bases.base_segmenter.BaseSegmenter.forward` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_كلاسيفير_أساس_كلاسيفير` | `glasses_detector.bases.base_classifier.BaseClassifier` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_كلاسيفير_أساس_كلاسيفير_بروسيس` | `glasses_detector.bases.base_classifier.BaseClassifier.process` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_كلاسيفير_أساس_كلاسيفير_بريديكت` | `glasses_detector.bases.base_classifier.BaseClassifier.predict` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل` | `glasses_detector.bases.base_model.BaseModel` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل_إنشاء_أساس_موديل` | `glasses_detector.bases.base_model.BaseModel.create_base_model` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل_فوروارد` | `glasses_detector.bases.base_model.BaseModel.forward` | دالة |
| `جلاسيس_ديتيكتور_باسيس_أساس_موديل_أساس_موديل_قسّم_عند_كابيتالس` | `glasses_detector.bases.base_model.BaseModel.split_at_capitals` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_انيجلاسيس_فراميس_سيجمينتير` | `glasses_detector.segmenters.AnyglassesFramesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_جلاس_فراميس_سيجمينتير` | `glasses_detector.segmenters.GlassFramesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_سونجلاسيس_فراميس_سيجمينتير` | `glasses_detector.segmenters.SunglassesFramesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_فول_انيجلاسيس_سيجمينتير` | `glasses_detector.segmenters.FullAnyglassesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_فول_جلاسيس_سيجمينتير` | `glasses_detector.segmenters.FullGlassesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_فول_سونجلاسيس_سيجمينتير` | `glasses_detector.segmenters.FullSunglassesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_فول_يجلاسيس_سيجمينتير` | `glasses_detector.segmenters.FullEyeglassesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_سيجمينتيرس_يجلاسيس_فراميس_سيجمينتير` | `glasses_detector.segmenters.EyeglassesFramesSegmenter` | دالة |
| `جلاسيس_ديتيكتور_كلاسيفيرس_انيجلاسيس_كلاسيفير` | `glasses_detector.classifiers.AnyglassesClassifier` | دالة |
| `جلاسيس_ديتيكتور_كلاسيفيرس_انيجلاسيس_كلاسيفير_فوروارد` | `glasses_detector.classifiers.AnyglassesClassifier.forward` | دالة |
| `جلاسيس_ديتيكتور_كلاسيفيرس_سونجلاسيس_كلاسيفير` | `glasses_detector.classifiers.SunglassesClassifier` | دالة |
| `جلاسيس_ديتيكتور_كلاسيفيرس_يجلاسيس_كلاسيفير` | `glasses_detector.classifiers.EyeglassesClassifier` | دالة |
| `جلاسيس_ديتيكتور_موديلس_تيني_بيناري_سيجمينتير_تيني_بيناري_سيجمينتير` | `glasses_detector.models.tiny_binary_segmenter.TinyBinarySegmenter` | دالة |
| `جلاسيس_ديتيكتور_موديلس_تيني_بيناري_سيجمينتير_تيني_بيناري_سيجمينتير_فوروارد` | `glasses_detector.models.tiny_binary_segmenter.TinyBinarySegmenter.forward` | دالة |
| `جلاسيس_ديتيكتور_موديلس_تيني_بيناري_سيجمينتير_تيني_بيناري_سيجمينتير_هي_ثير` | `glasses_detector.models.tiny_binary_segmenter.TinyBinarySegmenter.hi_there` | دالة |
| `جلاسيس_ديتيكتور_موديلس_تيني_بيناري_كلاسيفير_تيني_بيناري_كلاسيفير` | `glasses_detector.models.tiny_binary_classifier.TinyBinaryClassifier` | دالة |
| `جلاسيس_ديتيكتور_موديلس_تيني_بيناري_كلاسيفير_تيني_بيناري_كلاسيفير_فوروارد` | `glasses_detector.models.tiny_binary_classifier.TinyBinaryClassifier.forward` | دالة |
