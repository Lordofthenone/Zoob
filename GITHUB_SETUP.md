# 📤 راهنمای آپلود به GitHub

## مرحله به مرحله

### 1️⃣ ایجاد Repository بر روی GitHub

1. رفتن به https://github.com/new
2. نام repository: `steel-ai-agent`
3. توضیح: `AI-Powered Steel Ingot Production Management System with Deepseek LLM`
4. Public یا Private (توصیه: Public برای استقرار روی Streamlit Cloud)
5. کلیک "Create repository"

---

### 2️⃣ آماده‌سازی پروژه محلی

```bash
# رفتن به دایرکتوری پروژه
cd /home/ubuntu/steel_ai_streamlit

# بررسی فایل‌های موجود
ls -la
```

**فایل‌های موجود:**
```
.github/workflows/tests.yml      ✅ CI/CD
.streamlit/config.toml           ✅ تنظیمات Streamlit
.streamlit/secrets.toml.example  ✅ نمونه secrets
.gitignore                       ✅ فایل‌های نادیده
CONTRIBUTING.md                  ✅ راهنمای مشارکت
DEPLOYMENT.md                    ✅ راهنمای استقرار
LICENSE                          ✅ لایسنس MIT
QUICKSTART.md                    ✅ شروع سریع
README.md                        ✅ مستندات اصلی
advanced_analysis.py             ✅ تحلیل پیشرفته LLM
app.py                           ✅ اپلیکیشن Streamlit
database.py                      ✅ مدیریت دیتابیس
deepseek_agent.py                ✅ یکپارچه‌سازی Deepseek
metallurgy.py                    ✅ الگوریتم‌های متالورژیکی
requirements.txt                 ✅ وابستگی‌ها
.env.example                     ✅ نمونه متغیرهای محیط
```

---

### 3️⃣ تهیه Git

```bash
# اگر git هنوز initialize نشده است
git init

# اضافه کردن تمام فایل‌ها
git add .

# Commit کردن
git commit -m "Initial commit: Steel AI Agent with Deepseek LLM Integration"

# بررسی status
git status
```

---

### 4️⃣ اتصال به GitHub

```bash
# اضافه کردن remote repository
git remote add origin https://github.com/YOUR_USERNAME/steel-ai-agent.git

# تغییر نام branch به main (اگر لازم باشد)
git branch -M main

# Push کردن
git push -u origin main
```

**نکته:** اگر خطای authentication دریافت کردید:
- استفاده کنید: Personal Access Token
- یا: SSH Key

---

### 5️⃣ تأیید آپلود

بر روی GitHub:
1. رفتن به https://github.com/YOUR_USERNAME/steel-ai-agent
2. بررسی اینکه تمام فایل‌ها آپلود شده‌اند
3. بررسی README.md

---

## 📋 فایل‌های لازم برای GitHub

### ✅ موجود:

| فایل | توضیح |
|------|-------|
| `app.py` | اپلیکیشن اصلی Streamlit |
| `metallurgy.py` | الگوریتم‌های متالورژیکی |
| `deepseek_agent.py` | یکپارچه‌سازی Deepseek LLM |
| `advanced_analysis.py` | تحلیل پیشرفته |
| `database.py` | مدیریت دیتابیس SQLite |
| `requirements.txt` | وابستگی‌های Python |
| `.env.example` | نمونه متغیرهای محیط |
| `.gitignore` | فایل‌های نادیده |
| `README.md` | مستندات اصلی |
| `QUICKSTART.md` | شروع سریع |
| `DEPLOYMENT.md` | راهنمای استقرار |
| `CONTRIBUTING.md` | راهنمای مشارکت |
| `LICENSE` | لایسنس MIT |
| `.streamlit/config.toml` | تنظیمات Streamlit |
| `.github/workflows/tests.yml` | CI/CD |

---

## 🔐 متغیرهای محیط

### برای توسعه محلی:

```bash
# کپی کردن .env.example
cp .env.example .env

# ویرایش .env
nano .env
```

محتوای `.env`:
```
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_API_URL=https://api.deepseek.com/v1
```

### برای Streamlit Cloud:

**نه** در `.env` بلکه در Streamlit Cloud Secrets:
1. رفتن به https://streamlit.io/cloud
2. انتخاب اپلیکیشن
3. Settings > Secrets
4. اضافه کردن:
```
DEEPSEEK_API_KEY = "your_api_key_here"
DEEPSEEK_API_URL = "https://api.deepseek.com/v1"
```

---

## 🚀 استقرار فوری بر روی Streamlit Cloud

### بعد از آپلود به GitHub:

1. رفتن به https://streamlit.io/cloud
2. کلیک "New app"
3. انتخاب:
   - GitHub account
   - Repository: `steel-ai-agent`
   - Branch: `main`
   - Main file: `app.py`
4. کلیک "Deploy"
5. منتظر بمانید (۲-۳ دقیقه)
6. اضافه کردن Secrets
7. اپلیکیشن آماده است!

**آدرس:** `https://your-username-steel-ai-agent.streamlit.app`

---

## 📊 GitHub Repository Settings

### تنظیمات توصیه شده:

1. **General:**
   - Description: `AI-Powered Steel Ingot Production Management`
   - Website: (اختیاری)
   - Topics: `streamlit`, `deepseek`, `ai`, `steel`, `metallurgy`

2. **Branches:**
   - Default branch: `main`
   - Branch protection rules: (اختیاری)

3. **Actions:**
   - Enable GitHub Actions
   - Allow all actions

4. **Pages:**
   - Source: Deploy from a branch
   - Branch: `main` / `docs` (اختیاری)

---

## 📝 فایل‌های اضافی (اختیاری)

### برای بهتر شدن README:

```markdown
# Steel AI Agent

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-username-steel-ai-agent.streamlit.app)
[![GitHub license](https://img.shields.io/github/license/your-username/steel-ai-agent)](https://github.com/your-username/steel-ai-agent/blob/main/LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
```

---

## 🔄 Git Workflow

### برای توسعه مستمر:

```bash
# 1. ایجاد branch جدید برای feature
git checkout -b feature/new-feature

# 2. ایجاد تغییرات
# ... کار کنید ...

# 3. Commit کردن
git commit -m "Add: new feature description"

# 4. Push کردن
git push origin feature/new-feature

# 5. ایجاد Pull Request بر روی GitHub
# (GitHub خودکار پیشنهاد می‌دهد)

# 6. بعد از merge، حذف branch
git branch -d feature/new-feature
```

---

## ✅ Checklist نهایی

- [ ] Repository بر روی GitHub ایجاد شده
- [ ] تمام فایل‌ها آپلود شده‌اند
- [ ] `.env.example` موجود است (بدون API Key)
- [ ] `.gitignore` صحیح است
- [ ] README.md واضح است
- [ ] LICENSE موجود است
- [ ] GitHub Actions enabled است
- [ ] Streamlit Cloud deployment آماده است
- [ ] Secrets بر روی Streamlit Cloud تنظیم شده‌اند

---

## 🎉 تمام!

اپلیکیشن شما اکنون بر روی GitHub است و آماده برای:
- ✅ Streamlit Cloud Deployment
- ✅ مشارکت دیگران
- ✅ Version Control
- ✅ CI/CD Automation

---

## 📞 نیاز به کمک؟

- بررسی [README.md](README.md)
- بررسی [DEPLOYMENT.md](DEPLOYMENT.md)
- بررسی [QUICKSTART.md](QUICKSTART.md)

**موفق باشید! 🚀**

