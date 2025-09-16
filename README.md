# Работа с ORM — выгрузка каталога товаров из CSV

Это готовое решение домашнего задания по загрузке каталога товаров из CSV-файла и сохранению всех позиций в базу данных (Django ORM).

## Содержимое
- приложение `products` с моделью `Product`
- management команда `import_products` для импорта CSV
- пример `sample_products.csv`
- инструкция по запуску

## Быстрый старт
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py import_products products/sample_products.csv
```

После запуска команда создаст или обновит записи товаров в базе данных.