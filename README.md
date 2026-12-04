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

## إعادة البناء

- المحتوى: `tools/content/g1.py` … `g3.py` (نصوص الكتاب، الشخصيات وأصواتها، الأنشطة). المحرّك: `tools/engine/`.
- البناء: `python3 tools/build.py 1` (يحتاج `pip install kokoro-onnx soundfile pillow` وملفَّي نموذج Kokoro في `KOKORO_DIR`، و`ffmpeg`).
- الملف الواحد: `python3 tools/make_offline.py 1 english1-offline.html` (يحتاج esbuild).
- التطبيق: `python3 tools/make_apk.py 1 <قالب.apk> <مفاتيح.p12> <كلمة_السر> english1.apk`.
