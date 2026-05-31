# 🧪 תן ביס - Automation Tests

## מבנה הפרויקט
```
tenbis_tests/
├── pages/
│   ├── base_page.py         ← פונקציות משותפות לכל הדפים
│   ├── home_page.py         ← דף הבית + חיפוש עיר
│   ├── register_page.py     ← דף הרשמה
│   └── restaurant_page.py  ← מסעדה + הוספת מנות
├── tests/
│   ├── test_registration.py ← טסט 1: הרשמה + popup
│   └── test_order_flow.py   ← טסט 2: זרימת הזמנה
├── conftest.py              ← הגדרות Playwright
├── pytest.ini               ← הגדרות pytest
└── requirements.txt
```

---

## 🚀 התקנה והרצה

### 1. התקנת תלויות
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. הרצת כל הטסטים
```bash
pytest
```

### 3. הרצת טסט ספציפי
```bash
# רק טסט הרשמה
pytest tests/test_registration.py -v

# רק טסט הזמנה
pytest tests/test_order_flow.py -v
```

### 4. הרצה עם דפדפן גלוי (ברירת מחדל)
הדפדפן מוגדר כ-`headless=False` ב-conftest.py - תראו את הכל קורה!

### 5. הרצה ברקע (ללא דפדפן)
שנו בconftest.py: `headless=True`

---

## 📋 הטסטים

| טסט | מה הוא בודק |
|-----|-------------|
| `test_register_popup_appears` | פתיחת חלון הרשמה + מילוי טופס + popup הצלחה |
| `test_order_flow_without_payment` | בחירת עיר אופקים → מסעדה → 3 מנות → דף תשלום |
