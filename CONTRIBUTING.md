# 🤝 مشارکت در Steel AI Agent

ما از مشارکت شما استقبال می‌کنیم! این راهنما نحوه مشارکت را توضیح می‌دهد.

---

## 🎯 چگونه کمک کنیم

### 1. گزارش Bug

اگر bug پیدا کردید:

1. بررسی کنید که bug قبلاً گزارش نشده است
2. ایجاد Issue جدید
3. توضیح دهید:
   - نسخه Python
   - نسخه Streamlit
   - مراحل تکرار
   - رفتار مورد انتظار
   - رفتار واقعی

### 2. درخواست ویژگی جدید

1. ایجاد Issue جدید با برچسب `enhancement`
2. توضیح ویژگی:
   - چرا مفید است
   - مثال استفاده
   - پیاده‌سازی پیشنهادی

### 3. ارسال Pull Request

```bash
# 1. Fork کردن repository
# (بر روی GitHub)

# 2. Clone کردن fork
git clone https://github.com/your-username/steel-ai-agent.git
cd steel-ai-agent

# 3. ایجاد branch جدید
git checkout -b feature/your-feature-name

# 4. ایجاد تغییرات
# ... تغییرات خود را اضافه کنید ...

# 5. Commit کردن
git commit -m "Add: description of changes"

# 6. Push کردن
git push origin feature/your-feature-name

# 7. ایجاد Pull Request
# (بر روی GitHub)
```

---

## 📋 استانداردهای کد

### Python Style Guide (PEP 8)

```python
# ✅ صحیح
def calculate_charge_optimization(
    grade: str,
    target_tonnage: float,
    scrap_composition: Dict[str, float],
) -> ChargeOptimizationResult:
    """Calculate optimal charge composition."""
    pass

# ❌ غلط
def calc(g, t, s):
    pass
```

### Docstrings

```python
def analyze_session(session_id: int) -> Dict[str, Any]:
    """
    Analyze a melting session.
    
    Args:
        session_id: ID of the session to analyze
    
    Returns:
        Dictionary containing analysis results
    
    Raises:
        ValueError: If session not found
    """
    pass
```

### Type Hints

```python
# ✅ استفاده کنید
def process_data(data: List[Dict[str, float]]) -> pd.DataFrame:
    pass

# ❌ نه
def process_data(data):
    pass
```

---

## 🧪 تست کردن

### اجرای تست‌ها:

```bash
# نصب pytest
pip install pytest pytest-cov

# اجرای تمام تست‌ها
pytest

# اجرای با coverage
pytest --cov=. --cov-report=html
```

### نوشتن تست:

```python
# tests/test_metallurgy.py
import pytest
from metallurgy import optimize_charge

def test_optimize_charge():
    """Test charge optimization."""
    result = optimize_charge(
        grade="3SP",
        target_tonnage=200,
        scrap_composition={"carbon": 0.05, "manganese": 0.3},
        dri_composition={"carbon": 0.02, "manganese": 0.05},
        scrap_cost=300,
        dri_cost=450,
        ferroalloy_cost=2.5,
    )
    
    assert result.scrap_percentage >= 0
    assert result.dri_percentage >= 0
    assert result.scrap_percentage + result.dri_percentage == 100
```

---

## 📝 Commit Messages

### فرمت:

```
<type>: <subject>

<body>

<footer>
```

### Types:

- `feat`: ویژگی جدید
- `fix`: رفع bug
- `docs`: تغییرات مستندات
- `style`: تغییرات formatting
- `refactor`: تغییرات کد بدون تغییر عملکرد
- `test`: اضافه کردن تست‌ها
- `chore`: تغییرات build یا dependencies

### مثال:

```
feat: Add advanced LLM analysis module

- Implement comprehensive session analysis
- Add quality prediction
- Add cost-benefit analysis

Closes #123
```

---

## 🔍 Code Review

### چیزهایی که بررسی می‌شوند:

1. **کیفیت کد:**
   - PEP 8 compliance
   - Type hints
   - Docstrings

2. **عملکرد:**
   - تست‌های جدید
   - بدون regression
   - Performance acceptable

3. **مستندات:**
   - README updated
   - Docstrings
   - Comments برای کد پیچیده

4. **امنیت:**
   - بدون hardcoded secrets
   - Input validation
   - Error handling

---

## 📚 ساختار پروژه

```
steel-ai-agent/
├── app.py                    # اپلیکیشن اصلی
├── metallurgy.py             # الگوریتم‌های متالورژیکی
├── deepseek_agent.py         # یکپارچه‌سازی LLM
├── advanced_analysis.py      # تحلیل پیشرفته
├── database.py               # مدیریت دیتابیس
├── tests/                    # تست‌ها
│   ├── test_metallurgy.py
│   ├── test_deepseek_agent.py
│   └── test_database.py
├── docs/                     # مستندات
├── requirements.txt          # وابستگی‌ها
└── README.md                 # راهنما
```

---

## 🚀 Development Setup

```bash
# 1. Clone کردن
git clone https://github.com/your-username/steel-ai-agent.git
cd steel-ai-agent

# 2. Virtual Environment
python3 -m venv venv
source venv/bin/activate

# 3. نصب dependencies
pip install -r requirements.txt
pip install pytest pytest-cov flake8 black

# 4. تنظیم pre-commit hooks
pip install pre-commit
pre-commit install

# 5. اجرای app
streamlit run app.py
```

---

## 📖 مستندات

### اضافه کردن مستندات:

1. **README.md:** راهنمای کلی
2. **QUICKSTART.md:** شروع سریع
3. **DEPLOYMENT.md:** استقرار
4. **Docstrings:** در کد
5. **Comments:** برای منطق پیچیده

---

## 🎓 Learning Resources

### Steel Metallurgy:
- GOST 380-2005 Standard
- Steel production fundamentals
- Induction furnace operation

### Python:
- PEP 8 Style Guide
- Type Hints (PEP 484)
- Docstring Conventions (PEP 257)

### Streamlit:
- Official Documentation
- Component Gallery
- Performance Tips

---

## 💬 Communication

### چنل‌های ارتباطی:

1. **GitHub Issues:** برای bug و feature requests
2. **GitHub Discussions:** برای سوالات و بحث
3. **Pull Requests:** برای کد review

---

## 📋 Checklist قبل از ارسال PR

- [ ] کد PEP 8 compliant است
- [ ] Type hints اضافه شده‌اند
- [ ] Docstrings نوشته شده‌اند
- [ ] تست‌های جدید اضافه شده‌اند
- [ ] تمام تست‌ها pass می‌شوند
- [ ] مستندات updated شده‌اند
- [ ] Commit messages واضح هستند
- [ ] بدون hardcoded secrets
- [ ] بدون breaking changes (یا توضیح داده شده)

---

## 🏆 مشارکت کنندگان

از تمام مشارکت کنندگان تشکر می‌کنیم! نام شما در این فایل اضافه خواهد شد.

---

## ❓ سوالات؟

- بررسی کنید [README.md](README.md)
- بررسی کنید [QUICKSTART.md](QUICKSTART.md)
- ایجاد GitHub Discussion
- ایجاد GitHub Issue

---

**ممنون از مشارکت شما! 🙏**

