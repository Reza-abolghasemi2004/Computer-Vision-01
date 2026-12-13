# تمرین اول مبانی بینایی کامپیوتر (CV-HW1)

پیاده‌سازی کامل تمرین اول درس مبانی بینایی کامپیوتر با Python، NumPy، OpenCV و Matplotlib در قالب یک Jupyter Notebook فارسی که هر ۱۷ سؤال را پوشش می‌دهد.

- **نویسندگان:** نام و شماره دانشجویی ۱ — نام و شماره دانشجویی ۲
- **درس / استاد:** ______
- **تاریخ:** ______

## محتوای تمرین

| بخش | موضوع | بارم | سؤال‌ها |
|---|---|---|---|
| اول | تحلیل و جداسازی رنگ‌ها (`Peppers.png`) | ۲۵ | p1q1 تا p1q7 |
| دوم | پردازش و بازیابی تصویر سند اسکن‌شده (`scanned_document.png`) | ۵۰ | p2q1 تا p2q5 |
| سوم | پردازش و بازیابی ویدئو (`park_video.mp4`) | ۲۵ | p3q1 تا p3q5 |

## ساختار پوشه

```text
CV-HW1/
├── CV_HW1.ipynb        نوت‌بوک اصلی (۱۷ سؤال: توضیح، کد، تحلیل)
├── CV_HW1.html         خروجی HTML نوت‌بوک (بعد از اجرا ساخته می‌شود)
├── cv_helpers.py       کدهای مشترک (بارگذاری، نویز، فیلترها، PSNR، ویدئو)
├── requirements.txt    کتابخانه‌های موردنیاز
├── README.md           همین فایل
├── DESCRIPTION.md      توضیح کوتاه پروژه
├── data/               فایل‌های ورودی (باید خودتان قرار دهید)
│   ├── Peppers.png
│   ├── scanned_document.png
│   └── park_video.mp4
└── outputs/            تصاویر و ویدئوهای تولیدشده (هنگام اجرا ساخته می‌شود)
```

## پیش‌نیازها

- Python نسخه ۳٫۹ یا بالاتر
- کتابخانه‌ها: `numpy`، `opencv-python`، `matplotlib`، `jupyter`
- SciPy لازم نیست و برای پیاده‌سازی فیلترهای اصلی استفاده نشده است.

## نصب و راه‌اندازی

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## اجرا

1. سه فایل ورودی را با همین نام‌ها در پوشه `data/` قرار دهید.
2. نوت‌بوک را باز کنید:

   ```bash
   jupyter notebook CV_HW1.ipynb
   ```

3. سلول‌ها را **به ترتیب از بالا تا پایین** اجرا کنید (Run All). نوت‌بوک ریشه پروژه را خودکار پیدا می‌کند و از ریشه پروژه یا از پوشه `notebooks/` هم قابل اجراست.
4. برای ساخت خروجی HTML:

   ```bash
   jupyter nbconvert --to html --execute CV_HW1.ipynb
   ```

## وابستگی سلول‌ها

سلول‌ها باید به ترتیب اجرا شوند، چون خروجی بعضی سؤال‌ها ورودی سؤال‌های بعدی است:

- `p1q7` به تصاویر `dark.png`، `equalized.png` و `stretched.png` از `p1q6` نیاز دارد.
- `p3q3` و `p3q4` به `noisy_video.mp4` از `p3q2` نیاز دارند.
- `p3q4` برای محاسبه PSNR به `filtered_video_1.mp4` از `p3q3` هم نیاز دارد.
- `p3q5` به خروجی همه مراحل ویدئو نیاز دارد.

## خروجی‌ها (پوشه `outputs/`)

تصاویر: `q1_1_original.png`، `q1_2_types.png`، `q1_3_rgb.png`، `q1_3_hsv.png`، `q1_4_green.png`، `q1_5_contrast.png`، `q1_6_enhance.png`، `q1_6_hist.png`، `q1_7_masks.png`، `q2_1_noise.png`، `q2_3_SaltPepper.png`، `q2_3_Gaussian.png`، `q2_4_edges.png`، `q3_1_frame.png`، `q3_2_noise.png`، `q3_5_compare.png`

ویدئوها (MP4): `noisy_video.mp4`، `filtered_video_1.mp4`، `filtered_video_2.mp4`

فایل‌های میانی: `dark.png`، `equalized.png`، `stretched.png`، `q2_sp.png`، `q2_gauss.png`

سلول «بررسی فایل‌های خروجی» در انتهای نوت‌بوک وجود این فایل‌ها را کنترل می‌کند.

## نکات پیاده‌سازی

- **فیلترگذاری دستی (بخش دوم):** `filter2d`، `gauss_kernel` و `median_filter` فقط با NumPy نوشته شده‌اند. از SciPy و توابع فیلتر OpenCV برای عملیات اصلی استفاده نشده است.
- **Cross-Correlation / Convolution:** `filter2d` به‌طور پیش‌فرض Cross-Correlation است؛ با `flip=True` کانولوشن واقعی می‌شود.
- **Padding:** حالت `reflect`، معادل `BORDER_REFLECT_101` در OpenCV.
- **OpenCV فقط برای:** خواندن/ذخیره تصویر و ویدئو، تبدیل فضای رنگی، `inRange`، `equalizeHist`، و مقایسه با توابع آماده در `p2q5` و پردازش ویدئو در بخش سوم.
- **نویز:** Salt & Pepper با چگالی ۰٫۰۵ و Gaussian با μ=۰ و σ=۲۵ در تصویر؛ در ویدئو چگالی ۵٪ و نویز مستقل برای هر فریم.
- **تکرارپذیری:** نویزهای تصویر با `seed=0` تولید می‌شوند.

## پارامترهایی که باید خودتان بررسی کنید

- **`LOWER` و `UPPER` سبز در `p1q4`:** مقادیر پیش‌فرض فقط نقطه شروع‌اند. ناحیه نمونه (`y0:y1, x0:x1`) را روی یک فلفل سبز بگذارید، ماسک را ببینید و مرزها را اصلاح کنید. همان مقادیر نهایی باید در `p1q7` بدون تغییر استفاده شوند.
- **آستانه باینری `T` در `p1q2`**، ضریب کنتراست در `p1q5` و `KSIZE` در `p3q3`.

## رفع اشکال

| مشکل | علت و راه‌حل |
|---|---|
| `FileNotFoundError` | فایل ورودی در `data/` نیست یا نام آن فرق دارد. |
| `ValueError: OpenCV could not decode` | فایل خراب است یا فرمت پشتیبانی‌نشده است. |
| `Cannot open video` یا `VideoWriter could not open` | کدک ویدئو نصب نیست؛ `opencv-python` را دوباره نصب کنید. |
| `Run p1q6.py first` در `p1q7` | سلول `p1q6` قبل از آن اجرا نشده است. |
| `ModuleNotFoundError: cv_helpers` | نوت‌بوک را داخل پوشه پروژه یا زیرپوشه `notebooks/` اجرا کنید. |
| رنگ‌های وارونه در نمایش | تصویر BGR مستقیم با Matplotlib رسم شده؛ از تابع `show` استفاده کنید. |

## وضعیت نتایج

این مخزن نتیجه‌ای از پیش درج‌شده ندارد. تمام تصاویر، عددها و ویدئوها هنگام اجرای نوت‌بوک روی فایل‌های `data/` تولید می‌شوند و بخش‌های «یادداشت نتایج من» باید پس از اجرا با مقادیر واقعی پر شوند.

## ساختار تحویل

پوشه نهایی با نام `CV-HW1-std#1-std#2` (به‌جای `std#1` و `std#2` شماره دانشجویی‌ها) شامل کدهای Python، نوت‌بوک، خروجی HTML، گزارش نهایی، تصاویر تولیدشده و سه ویدئوی MP4 تحویل داده می‌شود.
