🌐 [English](README.md) · **فارسی**

# GostardeBot

ربات تلگرام برای خودکارسازی تبادلات گسترده، ارسال و ریشات زمان‌بندی‌شده بنرها، سنجاق و ریپلای خودکار، و قفل زمان‌بندی‌شده کانال‌ها.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-2CA5E0?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.31-D71F00)
![SQLite](https://img.shields.io/badge/SQLite-database.db-003B57?logo=sqlite&logoColor=white)

## امکانات

- **مدیریت کانال‌ها**: کاربران می‌توانند کانال‌های خود را از طریق آیدی عددی (`-100...`)، یوزرنیم (`@username`) یا فوروارد پیام ثبت یا حذف کنند. وضعیت ادمین بودن ربات به صورت خودکار بررسی می‌شود و در صورت عزل شدن ربات، کانال از لیست حذف می‌گردد.
- **مدیریت بنرها**: امکان ثبت، مشاهده و حذف بنر در ۵ نوع پیش‌فرض (`خاله`، `عکسدار`، `شوگر`، `خطی`، `پست اخر`). بنرها در یک کانال اختصاصی ذخیره می‌شوند.
- **ریشات زمان‌بندی‌شده (ارسال خودکار)**: کرون‌جاب دقیقه‌ای (`aiocron`) در ساعت‌های تنظیم‌شده پست‌های قبلی (و ریپلای‌های آن‌ها) را حذف کرده و بنرهای جدید را با مدیریت `FloodWaitError` به کانال‌های ثبت‌شده فوروارد می‌کند.
- **سنجاق و ریپلای خودکار**: برای بنرهای نوع `خاله`، ربات پس از ارسال بنر، آن را در کانال سنجاق کرده و پیام ریپلای تنظیم‌شده را از کانال ریپلای‌ها روی آن ارسال می‌کند.
- **پست آخر و قفل کانال**: امکان تنظیم بازه زمانی قفل (`start_time` تا `end_time`) به صورت هر روز یا در تاریخ‌های مشخص (تقویم شمسی). در بازه قفل، کانال‌ها قفل شده و پیام‌های جدید حذف می‌شوند و در پایان بازه، کانال باز شده و بنر پست آخر حذف می‌گردد.
- **پنل مدیریت (ادمین)**:
  - تنظیم ساعت‌های ریشات و پیام‌های ریپلای برای هر نوع بنر
  - تنظیم زمان شروع و پایان قفل پست آخر، حالت روزانه و روزهای مشخص شمسی
  - مشاهده آمار کاربران و کانال‌های ثبت‌شده
  - افزودن و حذف ادمین (با محافظت از سازنده ربات)
  - انتقال اطلاعات (کانال‌ها و بنرها) از یک آیدی عددی به آیدی دیگر (`old_user_id:new_user_id`)

## فناوری‌های استفاده‌شده

- **کلاینت تلگرام**: [Telethon](https://github.com/LonamiWebs/Telethon) (`1.36.0`)
- **پایگاه داده و ORM**: [SQLAlchemy](https://www.sqlalchemy.org/) (`2.0.31`) به همراه SQLite (`database.db`)
- **زمان‌بندی**: [aiocron](https://github.com/gawel/aiocron) (`1.8`)
- **تقویم شمسی**: [jdatetime](https://github.com/slashmili/python-jalali) (`5.0.0`)

## ساختار پروژه

```text
GostardeBot/
├── config/
│   ├── __init__.py
│   ├── config.py          # تنظیمات ربات، آیدی ادمین‌ها و کانال‌های ذخیره‌سازی
│   └── strings.py         # متن‌ها و پیام‌های فارسی ربات
├── modules/
│   ├── __init__.py
│   ├── enums.py           # تعریف انواع بنر (BannerTypeEnum)
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py    # مدل‌های SQLAlchemy (User, Channel, Banner, BannerType, Reshot, Post, LastPost, Days)
│   └── handlers/
│       ├── __init__.py
│       ├── app.py         # راه‌اندازی کلاینت Telethon
│       ├── buttons.py     # دکمه‌های شیشه‌ای و callback data
│       ├── handlers.py    # هندلرهای پیام، دکمه، قفل کانال و تابع cron()
│       ├── rules.py       # فیلترهای دسترسی کاربران و ادمین‌ها
│       └── step.py        # مدیریت وضعیت مراحل ورودی کاربر
├── main.py                # نقطه ورود برنامه (create-table, defult-data, run-bot)
├── requarments.txt        # وابستگی‌های پایتون
└── README.md
```

## راه‌اندازی و نصب

۱. **کلون کردن مخزن**

   ```bash
   git clone https://github.com/Arbabpouri/GostardeBot.git
   cd GostardeBot
   ```

۲. **نصب کتابخانه‌ها**

   ```bash
   pip install -r requarments.txt
   ```

۳. **پیکربندی ربات**

   فایل `config/config.py` را باز کرده و مقادیر API تلگرام، توکن ربات، آیدی ادمین‌ها و کانال‌های ذخیره‌سازی را تنظیم کنید.

۴. **ساخت و مقداردهی اولیه پایگاه داده**

   ```bash
   python main.py create-table
   python main.py defult-data
   ```

۵. **اجرای ربات**

   ```bash
   python main.py run-bot
   ```

   *(یا به سادگی `python main.py`)*

## پیکربندی

تمامی تنظیمات در فایل `config/config.py` و داخل کلاس `BotConfig` قرار دارند:

| کلید | توضیح |
| --- | --- |
| `SESSION_NAME` | نام فایل سشن Telethon |
| `API_ID` | شناسه API دریافت‌شده از [my.telegram.org](https://my.telegram.org) |
| `API_HASH` | هش API دریافت‌شده از [my.telegram.org](https://my.telegram.org) |
| `BOT_TOKEN` | توکن ربات دریافت‌شده از [@BotFather](https://t.me/BotFather) |
| `BOT_USERNAME` | یوزرنیم ربات بدون `@` |
| `DEFULT_ADMINS_USER_ID` | مجموعه آیدی‌های عددی ادمین‌های پیش‌فرض |
| `CREATOR_USER_ID` | آیدی عددی سازنده ربات (غیرقابل حذف) |
| `BANNERS_CHANNEL_ID` | آیدی عددی کانال ذخیره بنرها |
| `REPLYS_CHANNEL_ID` | آیدی عددی کانال ذخیره پیام‌های ریپلای |

## نحوه استفاده

### دستورات خط فرمان

| دستور | کاربرد |
| --- | --- |
| `python main.py create-table` | ساخت جدول‌های پایگاه داده SQLite در `database.db` |
| `python main.py defult-data` | افزودن انواع بنر پیش‌فرض، رکورد پست آخر و ادمین‌های پیش‌فرض |
| `python main.py` یا `python main.py run-bot` | اجرای ربات تلگرام و زمان‌بند دقیقه‌ای |

### دستورات داخل ربات

| دستور | دسترسی | کاربرد |
| --- | --- | --- |
| `/start` | همه کاربران | باز کردن منوی اصلی (تنظیمات کانال و بخش بنر) |
| `/cancel` | همه کاربران | لغو عملیات چندمرحله‌ای فعلی |
| `/admin` یا `/panel` | فقط ادمین‌ها | باز کردن پنل مدیریت ادمین |

## ارتباط با ما

- تلگرام: [t.me/Jarrare](https://t.me/Jarrare)
- گیت‌هاب: [github.com/arbabpouri](https://github.com/arbabpouri)
