<p align="center"><img src="assets/track-banner.webp" width="100%" alt="Python از اولین خط تا پروژه‌های AI"></p>

<div dir="rtl">

# Python از اولین خط تا پروژه‌های AI

**[اولین درس](https://jozveh-ce.github.io/python/01-first-steps/01-hello.html)** · [سایت و جست‌وجو](https://jozveh-ce.github.io/python/) · [بستهٔ Notebook و پروژه‌ها](https://jozveh-ce.github.io/python/downloads/python-lessons.zip) · [مطالعهٔ آفلاین](https://jozveh-ce.github.io/python/downloads/python-offline.zip) · [برگهٔ مرور PDF](cheatsheet/python-cheatsheet-fa.pdf)

**[کارگاه‌های ۱۱ فصل](https://jozveh-ce.github.io/python/#workshops)** · [پروژهٔ تکمیلی: پیش‌بینی برای مشتری جدید](https://jozveh-ce.github.io/python/11-applied-ai/04-ai-project.html#project-lab)

در پایان هر فصل، یک مسئله را در سه مرحله حل کنید. جواب عددی را در مرورگر بسنجید، روش را بنویسید و حالت مرزی را با پاسخ تشریحی مقایسه کنید. در Notebook، پروژه و Testها را با بستهٔ کامل اجرا کنید.

اولین `print` و `input` را امتحان کنید. بعد به سراغ Function، OOP، Debugging و ساخت CLI بروید. چهار فصل پایانی به NumPy، pandas، Matplotlib، SciPy، scikit-learn و آشنایی عملی با PyTorch اختصاص دارند.

**۴۴ درس · ۱۱ آزمون فصل · ۲۶۴ سؤال · ۱۷۶ تمرین** · مسیر ۰۱ از [جزوه · مهندسی کامپیوتر به فارسی](https://github.com/jozveh-ce) · [همهٔ مسیرها](https://github.com/jozveh-ce/roadmap)

**[راهنمای خودآموز و رفع اشکال](https://jozveh-ce.github.io/python/#practice)** · در مجموع ۸۸ مثال حل‌شده در بخش اختصاصی درس‌ها؛ برای هر درس دو سؤال با کد اجرایی، خروجی و تحلیل. قبل از باز کردن پاسخ، نتیجهٔ خودتان را بنویسید. [راهنمای متنی](STUDY.md)

## از کدام نسخه استفاده کنم؟

- **بدون نصب:** [سایت دوره](https://jozveh-ce.github.io/python/)، با تم تیره، جست‌وجو، ادامه از آخرین درس، تصویر قابل بزرگ‌نمایی و تصحیح مستقل Quiz درس و آزمون فصل. برای خواندن آفلاین بستهٔ مرورگر را کامل استخراج کنید و `index.html` را باز کنید.
- **برای اجرا:** [بستهٔ کامل](https://jozveh-ce.github.io/python/downloads/python-lessons.zip) را بگیرید، همهٔ پوشه‌ها را با هم نگه دارید و [راهنمای نصب و مطالعه](STUDY.md) را بخوانید. دانلود یک Notebook به‌تنهایی برای تصویرها و ماژول مشترک کافی نیست.
- **در هر درس:** خروجی را پیش‌بینی کنید، مثال را تغییر دهید، Quiz را پاسخ دهید و سه تمرین با راه‌حل تاشو را حل کنید. در تمرین چهارم، بدنهٔ `solve` را در Jupyter کامل کنید. نتیجه همان‌جا با چند Test کنترل می‌شود. Testهای آموزشی جای Code Review را نمی‌گیرند.
- **پایان هر فصل:** در آخرین درس فصل چهار سناریوی تازه برای پیش‌بینی خروجی، Debugging و تصمیم عملی وجود دارد. امتیاز این بخش مستقل است. هدف پیشنهادی، سه پاسخ درست از چهار و اجرای موفق تمرین کدنویسی است.

اصطلاحات فنی به زبان اصلی آمده‌اند؛ نقش هر اصطلاح در مثال به فارسی توضیح داده می‌شود. برای تغییر تم در JupyterLab، از Settings → Theme استفاده کنید. رنگ GitHub از تنظیمات حساب و مرورگر می‌آید.

## مسیرهای پیشنهادی

- **از صفر:** فصل‌های ۱ تا ۷ به ترتیب. برای ورودی واقعی در درس اول مقدار `interactive` را `True` کنید و بعد از آزمایش برای Run All به `False` برگردانید.
- **داده و AI:** اگر Function، File، Exception و Class را بلدید، [از NumPy شروع کنید](https://jozveh-ce.github.io/python/08-numerics/01-arrays.html). در فصل ۱۰ از GroupKFold و TimeSeriesSplit تا Decision Tree و Random Forest را آزمایش می‌کنید. فصل ۱۱ NLP فارسی، PCA، Clustering، یک Neural Network از صفر، PyTorch روی CPU و ارزیابی مدل ارقام را دارد. این بخش جایگزین دورهٔ تخصصی Deep Learning نیست.
- **پروژه‌ها:** [دفتر خرج](https://jozveh-ce.github.io/python/04-files/04-budget.html) · [مطالعه با CLI و CI](projects/study-cli/) · [پروژهٔ نهایی و Rubric](projects/digits-lab/). در پروژهٔ ارقام دادهٔ استاندارد digits استفاده می‌شود، نه دست‌خط فارسی.
- **کارگاه تکمیلی:** Binary I/O، Bitwise Operators، Custom Exception، Generator سفارشی، ABC، یک API واقعی روی Loopback، Multiprocessing، Ruff و mypy. تمرین PyTorch وابستگی جداگانه دارد. بخش‌های عادی به GPU یا حساب Cloud نیاز ندارند.

<p align="center"><img src="lessons/11-applied-ai/images/04-ai-project-map.webp" alt="نقشهٔ ۱۱ فصل Python" width="100%"></p>

### فصل ۱ · از print تا if

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۱٫۱|[اولین برنامه با print و input](https://jozveh-ce.github.io/python/01-first-steps/01-hello.html)|۴۵ دقیقه|[Notebook](lessons/01-first-steps/01-hello.ipynb)|
|۱٫۲|[Variable، Data Type و Operator](https://jozveh-ce.github.io/python/01-first-steps/02-numbers.html)|۵۰ دقیقه|[Notebook](lessons/01-first-steps/02-numbers.ipynb)|
|۱٫۳|[String، Slice و متن فارسی](https://jozveh-ce.github.io/python/01-first-steps/03-strings.html)|۵۰ دقیقه|[Notebook](lessons/01-first-steps/03-strings.ipynb)|
|۱٫۴|[شرط‌ها با if، elif، else و match](https://jozveh-ce.github.io/python/01-first-steps/04-decisions.html)|۵۰ دقیقه|[Notebook](lessons/01-first-steps/04-decisions.ipynb)|

**[آزمون فصل ۱ · ۴ سناریو](https://jozveh-ce.github.io/python/01-first-steps/04-decisions.html#chapter-exam)**

### فصل ۲ · Loop و Collection

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۲٫۱|[پیمایش با for، range و enumerate](https://jozveh-ce.github.io/python/02-collections/01-for.html)|۵۰ دقیقه|[Notebook](lessons/02-collections/01-for.ipynb)|
|۲٫۲|[while، break و continue](https://jozveh-ce.github.io/python/02-collections/02-while.html)|۵۰ دقیقه|[Notebook](lessons/02-collections/02-while.ipynb)|
|۲٫۳|[List، Tuple و تفاوت Copyها](https://jozveh-ce.github.io/python/02-collections/03-lists.html)|۵۵ دقیقه|[Notebook](lessons/02-collections/03-lists.ipynb)|
|۲٫۴|[Dictionary و Set؛ شمارش واژه‌ها](https://jozveh-ce.github.io/python/02-collections/04-mappings.html)|۵۵ دقیقه|[Notebook](lessons/02-collections/04-mappings.ipynb)|

**[آزمون فصل ۲ · ۴ سناریو](https://jozveh-ce.github.io/python/02-collections/04-mappings.html#chapter-exam)**

### فصل ۳ · Function و حل مسئله

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۳٫۱|[Function، Parameter و return](https://jozveh-ce.github.io/python/03-functions/01-functions.html)|۵۵ دقیقه|[Notebook](lessons/03-functions/01-functions.ipynb)|
|۳٫۲|[Scope و طراحی ورودی Function](https://jozveh-ce.github.io/python/03-functions/02-scope.html)|۵۵ دقیقه|[Notebook](lessons/03-functions/02-scope.ipynb)|
|۳٫۳|[Comprehension، Sorting، zip و map](https://jozveh-ce.github.io/python/03-functions/03-transform.html)|۵۵ دقیقه|[Notebook](lessons/03-functions/03-transform.ipynb)|
|۳٫۴|[Binary Search، Recursion و Complexity](https://jozveh-ce.github.io/python/03-functions/04-algorithms.html)|۶۵ دقیقه|[Notebook](lessons/03-functions/04-algorithms.ipynb)|

**[آزمون فصل ۳ · ۴ سناریو](https://jozveh-ce.github.io/python/03-functions/04-algorithms.html#chapter-exam)**

### فصل ۴ · Exception، File و Module

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۴٫۱|[Traceback، Debugging و Exception](https://jozveh-ce.github.io/python/04-files/01-exceptions.html)|۵۰ دقیقه|[Notebook](lessons/04-files/01-exceptions.ipynb)|
|۴٫۲|[Path، File، CSV و JSON](https://jozveh-ce.github.io/python/04-files/02-files.html)|۶۰ دقیقه|[Notebook](lessons/04-files/02-files.ipynb)|
|۴٫۳|[Module، Package و Virtual Environment](https://jozveh-ce.github.io/python/04-files/03-modules.html)|۵۵ دقیقه|[Notebook](lessons/04-files/03-modules.ipynb)|
|۴٫۴|[پروژهٔ اول؛ دفتر خرج دانشجویی](https://jozveh-ce.github.io/python/04-files/04-budget.html)|۷۵ دقیقه|[Notebook](lessons/04-files/04-budget.ipynb)|

**[آزمون فصل ۴ · ۴ سناریو](https://jozveh-ce.github.io/python/04-files/04-budget.html#chapter-exam)**

### فصل ۵ · OOP و pytest

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۵٫۱|[Class، Instance و Method](https://jozveh-ce.github.io/python/05-objects/01-classes.html)|۵۵ دقیقه|[Notebook](lessons/05-objects/01-classes.ipynb)|
|۵٫۲|[Composition، Inheritance و Polymorphism](https://jozveh-ce.github.io/python/05-objects/02-composition.html)|۶۰ دقیقه|[Notebook](lessons/05-objects/02-composition.ipynb)|
|۵٫۳|[Dataclass، Type Hint و Protocol](https://jozveh-ce.github.io/python/05-objects/03-dataclasses.html)|۶۰ دقیقه|[Notebook](lessons/05-objects/03-dataclasses.ipynb)|
|۵٫۴|[آزمون خودکار با pytest](https://jozveh-ce.github.io/python/05-objects/04-testing.html)|۶۰ دقیقه|[Notebook](lessons/05-objects/04-testing.ipynb)|

**[آزمون فصل ۵ · ۴ سناریو](https://jozveh-ce.github.io/python/05-objects/04-testing.html#chapter-exam)**

### فصل ۶ · ابزارهای پیشرفتهٔ Python

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۶٫۱|[Iterator، Generator و پردازش Stream](https://jozveh-ce.github.io/python/06-advanced/01-streams.html)|۵۵ دقیقه|[Notebook](lessons/06-advanced/01-streams.ipynb)|
|۶٫۲|[Closure، Decorator و Context Manager](https://jozveh-ce.github.io/python/06-advanced/02-decorators.html)|۶۵ دقیقه|[Notebook](lessons/06-advanced/02-decorators.ipynb)|
|۶٫۳|[Regex، datetime و Counter](https://jozveh-ce.github.io/python/06-advanced/03-text-time.html)|۵۵ دقیقه|[Notebook](lessons/06-advanced/03-text-time.ipynb)|
|۶٫۴|[HTTP، API و Mock](https://jozveh-ce.github.io/python/06-advanced/04-services.html)|۶۰ دقیقه|[Notebook](lessons/06-advanced/04-services.ipynb)|

**[آزمون فصل ۶ · ۴ سناریو](https://jozveh-ce.github.io/python/06-advanced/04-services.html#chapter-exam)**

### فصل ۷ · Software Engineering با Python

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۷٫۱|[SQL و Transaction با SQLite](https://jozveh-ce.github.io/python/07-engineering/01-database.html)|۶۰ دقیقه|[Notebook](lessons/07-engineering/01-database.ipynb)|
|۷٫۲|[Thread، asyncio و Multiprocessing](https://jozveh-ce.github.io/python/07-engineering/02-concurrency.html)|۶۵ دقیقه|[Notebook](lessons/07-engineering/02-concurrency.ipynb)|
|۷٫۳|[Logging، Profiling و کیفیت کد](https://jozveh-ce.github.io/python/07-engineering/03-tooling.html)|۶۵ دقیقه|[Notebook](lessons/07-engineering/03-tooling.ipynb)|
|۷٫۴|[پروژهٔ CLI؛ ساخت و نصب یک ابزار](https://jozveh-ce.github.io/python/07-engineering/04-cli.html)|۷۵ دقیقه|[Notebook](lessons/07-engineering/04-cli.ipynb)|

**[آزمون فصل ۷ · ۴ سناریو](https://jozveh-ce.github.io/python/07-engineering/04-cli.html#chapter-exam)**

### فصل ۸ · AI ۱ · NumPy و Matplotlib

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۸٫۱|[NumPy؛ Array، Shape، dtype و Axis](https://jozveh-ce.github.io/python/08-numerics/01-arrays.html)|۵۵ دقیقه|[Notebook](lessons/08-numerics/01-arrays.ipynb)|
|۸٫۲|[Vectorization و Broadcasting](https://jozveh-ce.github.io/python/08-numerics/02-vectorization.html)|۶۰ دقیقه|[Notebook](lessons/08-numerics/02-vectorization.ipynb)|
|۸٫۳|[Linear Algebra و Gradient Descent](https://jozveh-ce.github.io/python/08-numerics/03-gradient.html)|۷۰ دقیقه|[Notebook](lessons/08-numerics/03-gradient.ipynb)|
|۸٫۴|[تحلیل بصری با Matplotlib](https://jozveh-ce.github.io/python/08-numerics/04-visualization.html)|۶۰ دقیقه|[Notebook](lessons/08-numerics/04-visualization.ipynb)|

**[آزمون فصل ۸ · ۴ سناریو](https://jozveh-ce.github.io/python/08-numerics/04-visualization.html#chapter-exam)**

### فصل ۹ · AI ۲ · pandas و SciPy

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۹٫۱|[pandas؛ DataFrame، loc و iloc](https://jozveh-ce.github.io/python/09-data/01-dataframes.html)|۵۵ دقیقه|[Notebook](lessons/09-data/01-dataframes.ipynb)|
|۹٫۲|[Data Cleaning و Missing Value](https://jozveh-ce.github.io/python/09-data/02-cleaning.html)|۶۵ دقیقه|[Notebook](lessons/09-data/02-cleaning.ipynb)|
|۹٫۳|[GroupBy، Join و Pivot Table](https://jozveh-ce.github.io/python/09-data/03-joins.html)|۶۰ دقیقه|[Notebook](lessons/09-data/03-joins.ipynb)|
|۹٫۴|[Time Series، EDA و Bootstrap](https://jozveh-ce.github.io/python/09-data/04-timeseries.html)|۶۵ دقیقه|[Notebook](lessons/09-data/04-timeseries.ipynb)|

**[آزمون فصل ۹ · ۴ سناریو](https://jozveh-ce.github.io/python/09-data/04-timeseries.html#chapter-exam)**

### فصل ۱۰ · AI ۳ · Machine Learning

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۱۰٫۱|[اولین مدل با scikit-learn](https://jozveh-ce.github.io/python/10-models/01-first-model.html)|۶۰ دقیقه|[Notebook](lessons/10-models/01-first-model.ipynb)|
|۱۰٫۲|[Pipeline و Cross-Validation](https://jozveh-ce.github.io/python/10-models/02-pipelines.html)|۷۰ دقیقه|[Notebook](lessons/10-models/02-pipelines.ipynb)|
|۱۰٫۳|[Classification و انتخاب Threshold](https://jozveh-ce.github.io/python/10-models/03-classification.html)|۶۵ دقیقه|[Notebook](lessons/10-models/03-classification.ipynb)|
|۱۰٫۴|[Regression و تحلیل خطا](https://jozveh-ce.github.io/python/10-models/04-regression.html)|۶۵ دقیقه|[Notebook](lessons/10-models/04-regression.ipynb)|

**[آزمون فصل ۱۰ · ۴ سناریو](https://jozveh-ce.github.io/python/10-models/04-regression.html#chapter-exam)**

### فصل ۱۱ · AI ۴ · از NLP تا Model Card

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۱۱٫۱|[NLP فارسی، TF-IDF و Sparse Matrix](https://jozveh-ce.github.io/python/11-applied-ai/01-persian-nlp.html)|۶۵ دقیقه|[Notebook](lessons/11-applied-ai/01-persian-nlp.ipynb)|
|۱۱٫۲|[PCA و Clustering](https://jozveh-ce.github.io/python/11-applied-ai/02-clusters.html)|۶۵ دقیقه|[Notebook](lessons/11-applied-ai/02-clusters.ipynb)|
|۱۱٫۳|[Neural Network، Backprop و PyTorch](https://jozveh-ce.github.io/python/11-applied-ai/03-neural.html)|۷۵ دقیقه|[Notebook](lessons/11-applied-ai/03-neural.ipynb)|
|۱۱٫۴|[پروژهٔ نهایی؛ از داده تا Model Card](https://jozveh-ce.github.io/python/11-applied-ai/04-ai-project.html)|۷۵ دقیقه|[Notebook](lessons/11-applied-ai/04-ai-project.ipynb)|

**[آزمون فصل ۱۱ · ۴ سناریو](https://jozveh-ce.github.io/python/11-applied-ai/04-ai-project.html#chapter-exam)**

## منابع، کنترل کیفیت و مشارکت

[راهنمای منابع و اعتباردهی](SOURCES.md) · [راهنمای مطالعه و تمرین](STUDY.md) · [برگهٔ چاپی](cheatsheet/python-cheatsheet-fa.pdf) · [وضعیت CI](https://github.com/jozveh-ce/python/actions/workflows/verify.yml)

<p align="center"><img src="lessons/11-applied-ai/images/04-ai-project-sheet.webp" alt="برگهٔ مرور Python" width="100%"></p>

یک Workflow نسخهٔ مرورگر را از خروجی ذخیره‌شده می‌سازد؛ Workflow جدا روی شاخهٔ اصلیِ بازبینی‌شده، Notebookها و پاسخ‌های نمونه را در Kernel مستقل آزمایش می‌کند. فقط کدی را اجرا کنید که قبلاً بررسی کرده‌اید. [راهنمای نگهداری](tools/README.md) · [گزارش اشکال](https://github.com/jozveh-ce/python/issues) · [گفت‌وگو](https://github.com/jozveh-ce/python/discussions)

متن و تصویر تألیفی تحت [CC BY-SA 4.0](LICENSE) و کد آموزشی تحت [MIT](LICENSE-CODE) منتشر می‌شوند. داده‌ها، ابزارها و فونت‌ها مجوز مستقل خود را دارند. محتوای اولیه با کمک AI تهیه شده است. اجرای خودکار، بازبینی مستقل انسانی را جایگزین نمی‌کند.

</div>
