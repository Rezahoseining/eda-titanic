#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
تحلیل اکتشافی داده (EDA) روی دیتاست Titanic
سازگار با Python 3.12 و matplotlib جدید (3.9+)
ذخیره نمودارها در پوشه plots/ — بدون خطا
"""

import os
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# ✅ حذف plt.style.use — دیگر نیازی نیست!
# seaborn به‌طور خودکار ظاهر زیبا اعمال می‌کند
sns.set_palette("husl")  # فقط تنظیم رنگ‌ها
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['savefig.dpi'] = 150
plt.rcParams['savefig.bbox'] = 'tight'

# ایجاد پوشه خروجی
os.makedirs('plots', exist_ok=True)

print("🚀 شروع تحلیل اکتشافی داده (EDA) روی دیتاست Titanic...")

# --- بارگذاری داده ---
titanic = sns.load_dataset('titanic')
print(f"✅ دیتاست بارگذاری شد. ردیف‌ها: {titanic.shape[0]}, ستون‌ها: {titanic.shape[1]}")

# --- پاک‌سازی ---
if 'deck' in titanic.columns:
    titanic = titanic.drop(columns=['deck'])
titanic = titanic.dropna(subset=['age', 'embarked'])
for col in ['survived', 'pclass', 'sex', 'embarked']:
    if col in titanic.columns:
        titanic[col] = titanic[col].astype('category')

print(f"🧹 پاک‌سازی انجام شد. ردیف‌های باقی‌مانده: {titanic.shape[0]}")

# --- نمودار 1: توزیع عددی ---
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.histplot(titanic, x='age', bins=30, kde=True, ax=axes[0])
axes[0].set_title('توزیع سن مسافران')
sns.histplot(titanic, x='fare', bins=30, kde=True, ax=axes[1])
axes[1].set_title('توزیع هزینه بلیط')
plt.tight_layout()
plt.savefig('plots/age_fare_distributions.png')
plt.close()
print("🖼️ نمودار توزیع سن و هزینه ذخیره شد.")

# --- نمودار 2: توزیع دسته‌ای ---
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
sns.countplot(data=titanic, x='sex', ax=axes[0, 0])
sns.countplot(data=titanic, x='pclass', ax=axes[0, 1])
sns.countplot(data=titanic, x='survived', ax=axes[1, 0])
sns.countplot(data=titanic, x='embarked', ax=axes[1, 1])
axes[0,0].set_title('جنسیت'); axes[0,1].set_title('کلاس')
axes[1,0].set_title('بقا'); axes[1,1].set_title('بندر')
plt.tight_layout()
plt.savefig('plots/categorical_counts.png')
plt.close()
print("🖼️ نمودارهای دسته‌ای ذخیره شد.")

# --- نمودار 3: بقا بر اساس جنسیت و کلاس ---
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
sns.barplot(data=titanic, x='sex', y='survived', hue='pclass', errorbar=None, ax=axes[0])
sns.barplot(data=titanic, x='pclass', y='survived', hue='sex', errorbar=None, ax=axes[1])
axes[0].set_title('بقا: جنسیت + کلاس')
axes[1].set_title('بقا: کلاس + جنسیت')
plt.tight_layout()
plt.savefig('plots/survival_by_sex_class.png')
plt.close()
print("🖼️ نمودار بقا ذخیره شد.")

# --- نمودار 4: Boxplot سن ---
plt.figure(figsize=(10, 6))
sns.boxplot(data=titanic, x='pclass', y='age', hue='sex')
plt.title('توزیع سن بر اساس کلاس و جنسیت')
plt.savefig('plots/boxplot_age_by_class_sex.png')
plt.close()
print("🖼️ نمودار جعبه‌ای ذخیره شد.")

# --- نمودار 5: همبستگی ---
numeric_cols = titanic.select_dtypes(include=[np.number]).columns
corr = titanic[numeric_cols].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, fmt='.2f')
plt.title('ماتریس همبستگی')
plt.savefig('plots/correlation_matrix.png')
plt.close()
print("🖼️ ماتریس همبستگی ذخیره شد.")

print("\n🎉 تحلیل EDA با موفقیت به پایان رسید!")
print("📂 تمام نمودارها در پوشه `plots/` ذخیره شدند.")