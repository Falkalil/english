# الإنجليزي — We Can! الكتب التفاعلية

كتب الإنجليزي التفاعلية (We Can!) للصفوف الأول والثاني والثالث الابتدائي — الفصل الدراسي الأول، مبنية من كتب الطالب (مع كتاب التمارين).

- الكتب: `grade1/` · `grade2/` · `grade3/` — الكتاب على المكتب، التقليب باتجاه الكتاب الإنجليزي، التظليل والكتابة على الصفحات، الدروس التفاعلية، الألعاب، العجلة الدوّارة وأدوات الصف.
- النطق: أصوات عصبية طبيعية مولَّدة مسبقًا (تعمل دون إنترنت وداخل التطبيق): صوت مختلف لكل شخصية في الحوارات (ولد / بنت / معلم / لبيب / لبيبة)، ونطق كل كلمة، واسم كل حرف وصوته.
- ملفات التحميل (APK والنسخة ذات الملف الواحد) في فرع `downloads` حتى لا تدخل في موقع GitHub Pages.

تصميم: أ. فهد الشيخي

## الروابط

- الصف الأول: https://falkalil.github.io/english/grade1/ · [APK](https://github.com/Falkalil/english/raw/downloads/english1.apk) · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/english1-offline.html)
- الصف الثاني: https://falkalil.github.io/english/grade2/ · [APK](https://github.com/Falkalil/english/raw/downloads/english2.apk) · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/english2-offline.html)
- الصف الثالث: https://falkalil.github.io/english/grade3/ · [APK](https://github.com/Falkalil/english/raw/downloads/english3.apk) · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/english3-offline.html)

## Top Goal (الفصل الدراسي الأول)

- Top Goal 1: https://falkalil.github.io/english/topgoal1/ · [APK](https://github.com/Falkalil/english/raw/downloads/topgoal1.apk) · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/topgoal1-offline.html)
- Top Goal 2: https://falkalil.github.io/english/topgoal2/ · [APK](https://github.com/Falkalil/english/raw/downloads/topgoal2.apk) · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/topgoal2-offline.html)
- Top Goal 3: https://falkalil.github.io/english/topgoal3/ · [APK](https://github.com/Falkalil/english/raw/downloads/topgoal3.apk) · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/topgoal3-offline.html)
- Welcome + Units 1–4 من كتاب الطالب وكتاب التمارين. Top Goal 2 وTop Goal 3 بتسجيلات الكتاب الأصلية على أيقونات السمّاعة (٥٨ و٥٢ مسارًا)، وTop Goal 1 بنطقٍ طبيعيّ مولَّد مسبقًا مع التحكّم في السرعة.
- البناء: `tools/topgoal/` (المحتوى في `content/tg1.py` و`tg2.py` و`tg3.py`).

## Super Goal (المرحلة المتوسطة — الفصل الدراسي الأول)

- Super Goal 1 (الأول المتوسط): https://falkalil.github.io/english/supergoal1/ · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/supergoal1-offline.html)
- Super Goal 2 (الثاني المتوسط): https://falkalil.github.io/english/supergoal2/ · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/supergoal2-offline.html)
- Super Goal 3 (الثالث المتوسط): https://falkalil.github.io/english/supergoal3/ · [دون إنترنت (ملف واحد)](https://github.com/Falkalil/english/raw/downloads/supergoal3-offline.html)
- Part 1 من كتاب الطالب: Super Goal 1 و2 الوحدات 1–8 + EXPANSION، وSuper Goal 3 الوحدات 1–6 + EXPANSION. نطقٌ طبيعيّ مولَّد مسبقًا (لا تسجيلات أصلية مرفقة).
- البناء: `tools/supergoal/` (المحتوى في `content/sg1*.py` و`sg2*.py` و`sg3.py`): `python3 tools/supergoal/build.py 1`.

## إعادة البناء

- المحتوى: `tools/content/g1.py` … `g3.py` (نصوص الكتاب، الشخصيات وأصواتها، الأنشطة). المحرّك: `tools/engine/`.
- البناء: `python3 tools/build.py 1` (يحتاج `pip install kokoro-onnx soundfile pillow` وملفَّي نموذج Kokoro في `KOKORO_DIR`، و`ffmpeg`).
- الملف الواحد: `python3 tools/make_offline.py 1 english1-offline.html` (يحتاج esbuild).
- التطبيق: `python3 tools/make_apk.py 1 <قالب.apk> <مفاتيح.p12> <كلمة_السر> english1.apk`.
