# MusicStore — Магазин музичних інструментів (Django)

Лабораторна робота 3, Варіант 2.

## Встановлення та запуск

### 1. Створення та активація віртуального середовища

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# macOS / Linux:
source venv/bin/activate
```

### 2. Встановлення залежностей

```bash
pip install django pillow
```

> `pillow` потрібен для роботи з `ImageField` у моделі Instrument.

### 3. Виконання міграцій

```bash
python manage.py makemigrations instruments
python manage.py migrate
```

### 4. Створення суперкористувача

```bash
python manage.py createsuperuser
```

Введіть логін, email та пароль.

### 5. Запуск сервера

```bash
python manage.py runserver
```

Відкрийте у браузері: http://127.0.0.1:8000/admin/

---

## Структура проекту

```
MusicStore/
├── manage.py
├── README.md
├── MusicStore/              # Налаштування проекту
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── instruments/             # Додаток
    ├── __init__.py
    ├── apps.py
    ├── models.py            # Моделі Instrument та Order
    └── admin.py             # Реєстрація в адмін-панелі
```

---

## Моделі

### Instrument (Інструмент)
| Поле | Тип | Опис |
|------|-----|------|
| name | CharField | Назва інструменту |
| description | TextField | Опис |
| price | DecimalField | Ціна (грн) |
| stock | IntegerField | Кількість на складі |
| instrument_type | CharField | Тип (гітара, піано, тощо) |
| photo | ImageField | Фото інструменту (необов'язково) |

### Order (Замовлення)
| Поле | Тип | Опис |
|------|-----|------|
| instrument | ForeignKey | Зв'язок з Instrument |
| quantity | IntegerField | Кількість |
| customer_name | CharField | Ім'я клієнта |
| customer_email | EmailField | Email клієнта |
| order_date | DateTimeField | Дата замовлення (авто) |

---

## GitHub

```bash
git init
git add .
git commit -m "Лабораторна робота 3: Магазин музичних інструментів Django"
git remote add origin https://github.com/YOUR_USERNAME/MusicStore.git
git push -u origin master
```
