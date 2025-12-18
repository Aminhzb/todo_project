# 1. استفاده از نسخه سبک پایتون به عنوان پایه
FROM python:3.11-slim

# 2. جلوگیری از تولید فایل‌های pyc توسط پایتون
ENV PYTHONDONTWRITEBYTECODE 1
# 3. مشاهده لاگ‌ها به صورت زنده در کنسول
ENV PYTHONUNBUFFERED 1

# 4. تعیین پوشه کاری داخل کانتینر
WORKDIR /app

# 5. نصب پیش‌نیازهای سیستم (اگر نیاز باشد)
RUN apt-get update && apt-get install -y build-essential libpq-dev && rm -rf /var/lib/apt/lists/*

# 6. کپی فایل نیازمندی‌ها و نصب آن‌ها
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# 7. کپی کل کدهای پروژه به داخل کانتینر
COPY . /app/

# 8. باز کردن پورت 8000 برای دسترسی به جنگو
EXPOSE 8000

# 9. دستور اجرای سرور هنگام بالا آمدن کانتینر
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000/api/tasks"]