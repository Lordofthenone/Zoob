# 🚀 راهنمای استقرار - Steel AI Agent

## استقرار بر روی Streamlit Cloud

### مرحله 1: آماده‌سازی GitHub

```bash
# 1. ایجاد repository جدید بر روی GitHub
# نام: steel-ai-agent

# 2. Clone کردن پروژه
git clone https://github.com/your-username/steel-ai-agent.git
cd steel-ai-agent

# 3. اضافه کردن تمام فایل‌ها
git add .

# 4. Commit کردن
git commit -m "Initial commit: Steel AI Agent with Deepseek LLM"

# 5. Push کردن
git push -u origin main
```

### مرحله 2: استقرار بر روی Streamlit Cloud

1. **رفتن به Streamlit Cloud:**
   - آدرس: https://streamlit.io/cloud
   - ورود یا ثبت‌نام

2. **ایجاد اپلیکیشن جدید:**
   - کلیک "New app"
   - انتخاب GitHub account
   - انتخاب repository: `steel-ai-agent`
   - انتخاب branch: `main`
   - Main file path: `app.py`

3. **اضافه کردن Secrets:**
   - رفتن به "Advanced settings"
   - کلیک "Secrets"
   - اضافه کردن:
     ```
     DEEPSEEK_API_KEY = "your_api_key_here"
     DEEPSEEK_API_URL = "https://api.deepseek.com/v1"
     ```

4. **Deploy:**
   - کلیک "Deploy"
   - منتظر بمانید تا اپلیکیشن راه‌اندازی شود (۲-۳ دقیقه)

### مرحله 3: تأیید استقرار

- آدرس اپلیکیشن: `https://your-username-steel-ai-agent.streamlit.app`
- بررسی صفحه Dashboard
- ایجاد جلسه تست

---

## استقرار بر روی سرور شخصی (Linux/Ubuntu)

### الزامات:
- Python 3.8+
- pip
- Git

### مراحل:

```bash
# 1. Clone کردن repository
git clone https://github.com/your-username/steel-ai-agent.git
cd steel-ai-agent

# 2. ایجاد Virtual Environment
python3 -m venv venv
source venv/bin/activate  # برای Linux/Mac
# یا
venv\Scripts\activate  # برای Windows

# 3. نصب وابستگی‌ها
pip install -r requirements.txt

# 4. تنظیم متغیرهای محیط
cp .env.example .env
nano .env  # ویرایش و اضافه کردن API Key

# 5. اجرای اپلیکیشن
streamlit run app.py
```

### استقرار به عنوان Service (Systemd):

```bash
# 1. ایجاد فایل service
sudo nano /etc/systemd/system/steel-ai-agent.service
```

```ini
[Unit]
Description=Steel AI Agent Streamlit App
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/steel_ai_streamlit
Environment="PATH=/home/ubuntu/steel_ai_streamlit/venv/bin"
ExecStart=/home/ubuntu/steel_ai_streamlit/venv/bin/streamlit run app.py --server.port=8501 --server.address=0.0.0.0
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# 2. فعال کردن service
sudo systemctl daemon-reload
sudo systemctl enable steel-ai-agent
sudo systemctl start steel-ai-agent

# 3. بررسی وضعیت
sudo systemctl status steel-ai-agent

# 4. مشاهده logs
sudo journalctl -u steel-ai-agent -f
```

---

## استقرار بر روی Docker

### Dockerfile:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# نصب وابستگی‌های سیستم
RUN apt-get update && apt-get install -y \
    git \
    && rm -rf /var/lib/apt/lists/*

# کپی کردن فایل‌ها
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# تنظیم Streamlit
RUN mkdir -p ~/.streamlit && \
    echo "[server]" > ~/.streamlit/config.toml && \
    echo "headless = true" >> ~/.streamlit/config.toml && \
    echo "port = 8501" >> ~/.streamlit/config.toml && \
    echo "enableXsrfProtection = false" >> ~/.streamlit/config.toml

# Expose port
EXPOSE 8501

# اجرای اپلیکیشن
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
```

### Docker Compose:

```yaml
version: '3.8'

services:
  steel-ai-agent:
    build: .
    ports:
      - "8501:8501"
    environment:
      - DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}
      - DEEPSEEK_API_URL=https://api.deepseek.com/v1
    volumes:
      - ./steel_agent.db:/app/steel_agent.db
    restart: always
```

### اجرا:

```bash
# Build و run
docker-compose up -d

# مشاهده logs
docker-compose logs -f

# توقف
docker-compose down
```

---

## استقرار بر روی Heroku

### مراحل:

```bash
# 1. نصب Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# 2. Login
heroku login

# 3. ایجاد اپلیکیشن
heroku create steel-ai-agent

# 4. اضافه کردن Buildpack
heroku buildpacks:add heroku/python

# 5. تنظیم متغیرهای محیط
heroku config:set DEEPSEEK_API_KEY="your_api_key_here"
heroku config:set DEEPSEEK_API_URL="https://api.deepseek.com/v1"

# 6. Deploy
git push heroku main

# 7. مشاهده logs
heroku logs --tail
```

### Procfile:

```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true
```

---

## استقرار بر روی AWS

### با استفاده از EC2:

```bash
# 1. SSH به instance
ssh -i your-key.pem ubuntu@your-instance-ip

# 2. نصب Python و Git
sudo apt-get update
sudo apt-get install -y python3.11 python3-pip git

# 3. Clone کردن repository
git clone https://github.com/your-username/steel-ai-agent.git
cd steel-ai-agent

# 4. نصب وابستگی‌ها
pip3 install -r requirements.txt

# 5. اجرای اپلیکیشن
streamlit run app.py --server.address=0.0.0.0 --server.port=8501
```

### با استفاده از Elastic Beanstalk:

```bash
# 1. نصب EB CLI
pip install awsebcli

# 2. Initialize
eb init -p python-3.11 steel-ai-agent

# 3. Create environment
eb create steel-ai-agent-env

# 4. Deploy
eb deploy

# 5. Open
eb open
```

---

## استقرار بر روی Google Cloud Run

```bash
# 1. Authenticate
gcloud auth login

# 2. Set project
gcloud config set project YOUR_PROJECT_ID

# 3. Build image
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/steel-ai-agent

# 4. Deploy
gcloud run deploy steel-ai-agent \
  --image gcr.io/YOUR_PROJECT_ID/steel-ai-agent \
  --platform managed \
  --region us-central1 \
  --set-env-vars DEEPSEEK_API_KEY=your_api_key \
  --allow-unauthenticated
```

---

## نکات امنیتی

### ✅ بهترین روش‌ها:

1. **Secrets Management:**
   - هرگز API Key را در کد قرار ندهید
   - از متغیرهای محیط استفاده کنید
   - در Streamlit Cloud از Secrets استفاده کنید

2. **HTTPS:**
   - همیشه HTTPS استفاده کنید
   - Streamlit Cloud خودکار HTTPS فراهم می‌کند

3. **Authentication:**
   - برای سرورهای خصوصی، احراز هویت اضافه کنید
   - از reverse proxy (Nginx) استفاده کنید

4. **Database:**
   - برای production، از PostgreSQL استفاده کنید
   - Backup منظم بگیرید

---

## Monitoring و Logging

### Streamlit Cloud:
- Logs خودکار در dashboard
- Error tracking

### سرور شخصی:
```bash
# مشاهده logs
tail -f /var/log/steel-ai-agent.log

# یا با systemd
journalctl -u steel-ai-agent -f
```

### Docker:
```bash
docker-compose logs -f steel-ai-agent
```

---

## Troubleshooting

### مشکل: "Port already in use"
```bash
# تغییر port
streamlit run app.py --server.port=8502
```

### مشکل: "Module not found"
```bash
# دوباره نصب کنید
pip install -r requirements.txt --force-reinstall
```

### مشکل: "API Key not found"
```bash
# بررسی .env
cat .env

# یا متغیرهای محیط
echo $DEEPSEEK_API_KEY
```

---

## Performance Optimization

### برای بهتر شدن سرعت:

1. **Caching:**
   - استفاده از `@st.cache_data`
   - استفاده از `@st.cache_resource`

2. **Database:**
   - Index کردن جداول
   - Query optimization

3. **Frontend:**
   - Lazy loading
   - Image optimization

---

## Backup و Recovery

### Backup دیتابیس:

```bash
# SQLite
cp steel_agent.db steel_agent.db.backup

# یا
sqlite3 steel_agent.db ".backup steel_agent.db.backup"
```

### Restore:

```bash
cp steel_agent.db.backup steel_agent.db
```

---

**🎉 اپلیکیشن شما آماده برای استقرار است!**

