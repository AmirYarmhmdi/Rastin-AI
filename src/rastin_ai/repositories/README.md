Repositories define **what data should be stored, retrieved, updated, or deleted, and how these operations are performed**.

They separate the application logic from the database technology. For example, the application can use PostgreSQL or MongoDB without changing the Services. Only the Repository implementation needs to change.

`repositories` واسطه‌ای بین برنامه و دیتابیس است: سرویس‌ها از اینجا اطلاعات را می‌خوانند و ذخیره می‌کنند.

- `users.py` — اطلاعات کاربران را پیدا و ذخیره می‌کند.
- `organizations.py` — سازمان‌ها و اعضایشان را مدیریت می‌کند.
- `projects.py` — پروژه‌ها و اعضای هر پروژه را مدیریت می‌کند.
- `documents.py` — سندهای بارگذاری‌شده و ارتباطشان با فایل‌ها را ثبت می‌کند.
- `file_metadata.py` — مشخصات فایل‌ها، مثل اندازه و محل نگهداری‌شان را ثبت می‌کند.
- `project_documents.py` — فایل‌های داخل کتابخانه‌ی هر پروژه را مدیریت می‌کند.
- `conversations.py` — گفتگوها، پیام‌ها و فایل‌های پیوست‌شده را ذخیره می‌کند.
- `workflow_execution.py` — وضعیت و نتیجه‌ی کارهای در حال اجرا را ثبت می‌کند.
- `__init__.py` — این ابزارها را برای بقیه‌ی برنامه آماده و در دسترس می‌کند.