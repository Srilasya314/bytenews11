@echo off
cd /d "C:\Users\SRI LASYA BALABADRUN\newsdjango\bytenews"
call env\Scripts\activate.bat
python manage.py import_all_articles
