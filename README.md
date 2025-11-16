# 📊 تحلیل اکتشافی داده (EDA): دیتاست تایتانیک

این پروژه یک **تحلیل اکتشافی داده (Exploratory Data Analysis)** کامل روی دیتاست معروف **Titanic** انجام می‌دهد.  
هدف: آشنایی با پایه‌های پردازش داده با `pandas` و `numpy` و تجسم داده با `seaborn`.

---

## 🔍 چه چیزهایی یاد می‌گیرید؟

- بارگذاری و بررسی دیتاست با `seaborn`
- پاک‌سازی داده (حذف مقادیر گمشده، تبدیل نوع داده)
- تحلیل آماری توصیفی
- تجسم داده با انواع نمودار:
  - هیستوگرام + KDE (توزیع)
  - نمودارهای دسته‌ای (`countplot`)
  - نمودار جعبه‌ای (`boxplot`)
  - ماتریس همبستگی (`heatmap`)
- ذخیره خودکار تمام نمودارها به صورت PNG

---

## 📁 ساختار پروژه

eda_titanic/
├── eda_titanic.py # اسکریپت اصلی EDA
├── plots/ # پوشه خروجی نمودارها (تولید می‌شود)
│ ├── age_fare_distributions.png
│ ├── categorical_counts.png
│ ├── survival_by_sex_class.png
│ ├── boxplot_age_by_class_sex.png
│ └── correlation_matrix.png
├── README.md # این فایل
└── requirements.txt # وابستگی‌های پروژه


---

## ▶️ نحوه اجرا

1. وابستگی‌ها را نصب کنید:
   ```bash
   pip install -r requirements.txt