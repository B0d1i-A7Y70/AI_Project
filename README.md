# مشروع الـ Machine Learning: التنبؤ بعطل الماكينة (Predictive Maintenance)

## الفكرة في سطرين
ماكينة في مصنع عليها حساسات بتقرا 5 قراءات: حرارة الهوا، حرارة التشغيل، سرعة الدوران، العزم (Torque)، ومدة استهلاك العدّة (Tool wear).
البرنامج بياخد القراءات دي ويقول: **الماكينة هتعطل (Failure)** ولا **شغالة طبيعي (No failure)**، علشان فريق الصيانة يوقفها قبل ما تبوظ.

- **الداتا:** AI4I 2020 Predictive Maintenance من UCI، وفيها 10,000 صف و5 features كلها أرقام، ومفيهاش ولا قيمة ناقصة.
  اللينك: https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset
- **الـ 3 موديلات:** Logistic Regression و KNN و Random Forest.
- **أحسن موديل:** Random Forest، والـ Recall بتاعه 0.80: مسك 41 عطل من 51، ومعاه 38 إنذار غلط بس.
- **ليه الـ Recall؟** لأن الـ False Negative أسوأ: لو الماكينة هتعطل والموديل قال «سليمة»، خط الإنتاج كله هيقف.

> ⚠️ **مهم قبل التسليم:** المطلوب إن كل تيم يبقى ليه dataset مختلفة. سجّلوا اسم الداتا دي في ليستة التيمات بسرعة: «AI4I 2020 Predictive Maintenance».

## محتوى الفولدر
| الملف | هو إيه |
|---|---|
| `ML_Project.ipynb` | الـ Notebook: فيه الشغل كله (الداتا، والتقسيم، والـ 3 موديلات، والمقارنة، وحفظ الموديل) |
| `gui.py` | البرنامج اللي بشاشة (GUI): فيه خانة لكل feature وزرار Predict |
| `data/ai4i2020.csv` | الداتا نفسها |
| `models/best_model.joblib` | الموديل المحفوظ (Random Forest) |
| `outputs/` | الرسومات والجداول اللي الـ Notebook بيطلّعها |
| `report/Report.docx` و `report/Report.pdf` | التقرير جاهز، ناقصه أسامي التيم بس |
| `requirements.txt` | المكتبات اللي محتاجين تتنزل |

---

## خطوات التشغيل على VS Code (Windows)

### أولًا: تنزيل البرامج (مرة واحدة بس)
1. افتح موقع **python.org/downloads**، ودوس على الزرار الأصفر **«Download Python»**، وشغّل الملف اللي نزل.
2. في أول شاشة من التسطيب، علّم ✅ على خانة **«Add python.exe to PATH»** تحت خالص، وبعدين دوس **«Install Now»**.
3. افتح موقع **code.visualstudio.com**، ودوس **«Download for Windows»**، وسطّبه عادي (Next لحد Finish).

### ثانيًا: تنزيل البلاجينز (Extensions) في VS Code
4. افتح VS Code، ودوس على أيقونة **المربعات الأربعة** في الشريط الشمال (اسمها Extensions)، أو اضغط `Ctrl+Shift+X`.
5. في خانة البحث اللي فوق اكتب `Python`، واختار اللي مكتوب تحته **Microsoft**، ودوس **«Install»**.
6. في نفس الخانة اكتب `Jupyter`، واختار اللي تحته **Microsoft**، ودوس **«Install»**.

### ثالثًا: فتح المشروع وتنزيل المكتبات
7. انقل الفولدر ده على الجهاز في مكان اسمه إنجليزي، مثلًا `C:\ML_Project`. **ليه؟** لأن الحروف العربي في المسار ساعات بتعمل مشاكل على Windows.
8. في VS Code، من القائمة اللي فوق دوس **File**، وبعدين **Open Folder...**، واختار فولدر `ML_Project`، ودوس **«Select Folder»**. لو ظهرت رسالة «Do you trust the authors» دوس **«Yes, I trust the authors»**.
9. من القائمة اللي فوق دوس **Terminal**، وبعدين **New Terminal**. هتفتح شاشة سودا تحت.
10. اكتب في الـ Terminal السطر ده بالظبط واضغط Enter، واستنى لحد ما يخلص (دقيقة أو اتنين):
    ```
    py -m pip install -r requirements.txt
    ```

### رابعًا: تشغيل الـ Notebook
11. من الشريط الشمال (Explorer) دوس على ملف **`ML_Project.ipynb`**.
12. فوق على اليمين دوس على **«Select Kernel»**، وبعدين **«Python Environments...»**، واختار الـ Python اللي نزّلته (مكتوب جنبه رقم زي `3.13`).
13. فوق الملف دوس على زرار **«▷▷ Run All»**، واستنى حوالي دقيقة لحد ما كل الخلايا يظهر تحتها ✓ أخضر.
    - الخطوة دي بتحفظ الموديل من جديد على جهازك في `models/best_model.joblib`. **لازم تتعمل قبل الـ GUI.**

### خامسًا: تشغيل الـ GUI
14. من الشريط الشمال دوس على ملف **`gui.py`**.
15. فوق على اليمين دوس على زرار **▷ (Run Python File)**. هتفتح شاشة اسمها **«Machine Failure Predictor»**.
16. جرّب: دوس **«Load: Normal machine»**، والمفروض يطلع مربع أخضر مكتوب فيه «No failure». وبعدين دوس **«Load: Failing machine»**، والمفروض يطلع مربع أحمر مكتوب فيه «Failure».
17. ممكن تكتب أي أرقام في الخانات وتدوس **«Predict»** (أو Enter).

### سادسًا: التقرير
18. افتح **`report/Report.docx`** بالـ Word، واكتب أسامي التيم وأرقام القيد مكان `[Name 1]` و `[ID]`، في أول صفحة وفي آخر صفحة («What each team member did»). عدّل توزيع الشغل حسب اللي كل واحد عمله فعلًا.
19. من Word دوس **File**، وبعدين **Save As**، واختار نوع الملف **PDF**، ودوس **Save**.

---

## لو حصلت مشكلة
| اللي ظهر | الحل |
|---|---|
| `'py' is not recognized` | جرّب `python -m pip install -r requirements.txt`. ولو برضه مش شغال، سطّب Python تاني وعلّم على «Add python.exe to PATH» (الخطوة 2). |
| في الـ GUI ظهرت رسالة «Could not load the model» | ارجع للخطوة 13 ودوس «Run All» تاني، وبعدين شغّل الـ GUI. المشكلة دي بتحصل لما نسخة scikit-learn على الجهاز تختلف عن اللي اتحفظ بيها الموديل. |
| `ModuleNotFoundError` | الـ Kernel اللي في الخطوة 12 مش نفس الـ Python اللي اتسطب عليه المكتبات. اختار Python تاني من «Select Kernel»، أو كرر الخطوة 10. |

## إزاي المشروع بيغطي كل المطلوب في الـ PDF
| المطلوب | فين |
|---|---|
| 1a-c: dataset من UCI، وأكتر من 500 صف، و5 features أرقام، ومفيش missing | Notebook قسم 1 + التقرير قسم 1 |
| 1d: عدد الصفوف في كل class، وأنهي غلطة أسوأ FP ولا FN | Notebook قسم 1 (9661 / 339، والـ FN أسوأ) |
| 1e: تقسيم train/val/test بـ stratify و random_state، والـ test يتستخدم مرة واحدة | Notebook قسم 2 (70/15/15، random_state=42) |
| 2a-b: 3 موديلات، و train/val accuracy، و overfit/underfit | Notebook قسم 3 (جدول لكل موديل + رسمة + شرح) |
| 3a-b: accuracy وprecision وrecall وF1 وconfusion matrix، وجدول مقارنة واحد | Notebook قسم 4 |
| 4a-b: اختيار أحسن موديل بالـ recall وحفظه في ملف | Notebook قسم 5 + `models/best_model.joblib` |
| 5: GUI بتحمّل الموديل، وفيها خانة لكل feature وزرار Predict | `gui.py` (Tkinter) |
| 6: التقرير | `report/Report.docx` و `report/Report.pdf` |
