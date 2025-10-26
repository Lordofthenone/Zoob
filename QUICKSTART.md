# 🚀 شروع سریع - Steel AI Agent

## مراحل نصب و اجرا (۵ دقیقه)

### 1️⃣ نصب وابستگی‌ها

```bash
cd steel_ai_streamlit
pip install -r requirements.txt
```

### 2️⃣ تنظیم Deepseek API Key

```bash
# کپی کردن فایل نمونه
cp .env.example .env

# ویرایش فایل .env و اضافه کردن API Key
nano .env
```

**یا** بدون Deepseek (فقط الگوریتم‌های ریاضی):

```bash
# فقط فایل .env را ایجاد کنید بدون API Key
touch .env
```

### 3️⃣ اجرای اپلیکیشن

```bash
streamlit run app.py
```

اپلیکیشن در آدرس `http://localhost:8501` باز می‌شود.

---

## 📚 اولین استفاده

### مرحله 1: ایجاد جلسه جدید
1. از منوی ساید‌بار: **New Session** را انتخاب کنید
2. گرید را انتخاب کنید: **3SP** یا **5SP**
3. تن تولید هدف را وارد کنید (مثلاً 200)
4. کلیک کنید **Create Session**

### مرحله 2: ثبت تحلیل شیمیایی
1. به صفحه **Session Analysis** بروید
2. نتایج تحلیل را وارد کنید:
   - Carbon (C): 0.15-0.20%
   - Manganese (Mn): 0.40-0.65%
   - Silicon (Si): 0.15-0.30%
   - Phosphorus (P): < 0.040%
   - Sulfur (S): < 0.050%
3. کلیک کنید **Record Analysis**

### مرحله 3: دریافت توصیه‌های AI
1. کلیک کنید **Get AI Recommendations**
2. منتظر تحلیل Deepseek باشید (۲-۵ ثانیه)
3. نتایج را مشاهده کنید

### مرحله 4: بهینه‌سازی شارژ
1. به صفحه **Charge Optimization** بروید
2. ترکیب مواد اولیه را وارد کنید
3. هزینه‌ها را تعیین کنید
4. کلیک کنید **Optimize Charge**

### مرحله 5: کنترل کوره
1. به صفحه **Furnace Control** بروید
2. پارامترهای کوره را ثبت کنید:
   - Temperature: 1580-1640°C
   - Frequency: 950 Hz
   - Power: 50-85%
3. کلیک کنید **Record Parameters**
4. کلیک کنید **Calculate Trim Adjustment**

---

## 🎯 نمونه داده‌های تست

### برای گرید 3SP (200 تن)

**تحلیل شیمیایی:**
- Carbon: 0.16%
- Manganese: 0.45%
- Silicon: 0.20%
- Phosphorus: 0.025%
- Sulfur: 0.030%

**پارامترهای کوره:**
- Temperature: 1600°C
- Frequency: 950 Hz
- Power: 75%

**ترکیب مواد:**
- Scrap: C=0.05%, Mn=0.3%, Si=0.1%
- DRI: C=0.02%, Mn=0.05%, Si=0.05%
- Scrap Cost: $300/ton
- DRI Cost: $450/ton
- Ferroalloy Cost: $2.5/kg

---

## 🔧 تنظیمات پیشرفته

### استفاده بدون Deepseek (فقط الگوریتم‌ها)

اگر Deepseek API Key ندارید، سیستم با الگوریتم‌های ریاضی کار می‌کند:
- بهینه‌سازی شارژ ✅
- محاسبه اصلاح آلیاژ ✅
- تولید هشدارها ✅
- تحلیل Deepseek ❌

### فعال کردن Deepseek

```bash
# 1. دریافت API Key از https://api.deepseek.com
# 2. ویرایش .env
DEEPSEEK_API_KEY=your_key_here
DEEPSEEK_API_URL=https://api.deepseek.com/v1

# 3. ریستارت اپلیکیشن
streamlit run app.py
```

---

## 📊 نمودارهای تعاملی

سیستم نمودارهای تعاملی Plotly فراهم می‌کند:

- **Element Trend:** روند تغییر عناصر در طول ذوب
- **Furnace Parameters:** روند دما و قدرت کوره
- **Composition Comparison:** مقایسه با مشخصات GOST

---

## 💾 دیتابیس

دیتابیس SQLite خودکار ایجاد می‌شود:

```
steel_agent.db
```

تمام داده‌ها محلی ذخیره می‌شوند (بدون ارسال به سرور).

---

## 🐛 حل مشکلات رایج

### خطا: "ModuleNotFoundError"
```bash
# دوباره نصب کنید
pip install -r requirements.txt --force-reinstall
```

### خطا: "DEEPSEEK_API_KEY not found"
```bash
# .env را بررسی کنید
cat .env

# یا بدون API Key اجرا کنید
streamlit run app.py
```

### خطا: "Port 8501 already in use"
```bash
# از پورت دیگری استفاده کنید
streamlit run app.py --server.port 8502
```

---

## 📱 استقرار بر روی Streamlit Cloud

### مراحل:

1. **GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Streamlit Cloud:**
   - رفتن به https://streamlit.io/cloud
   - کلیک "New app"
   - انتخاب repository
   - اضافه کردن secret: `DEEPSEEK_API_KEY`
   - کلیک "Deploy"

---

## 📞 نیاز به کمک؟

- بررسی README.md برای اطلاعات کامل
- بررسی logs برای خطاها
- بررسی .env برای تنظیمات

---

**Happy Steel Production! 🏭⚙️**

