import csv
from django.core.management.base import BaseCommand
from django.db import transaction
from products.models import Product

class Command(BaseCommand):
    help = "Импорт каталога товаров из CSV. Создает новые записи или обновляет существующие по полю name."

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Путь к CSV-файлу')
        parser.add_argument('--delimiter', type=str, default=',', help='Разделитель в CSV-файле (по умолчанию ",")')
        parser.add_argument('--encoding', type=str, default='utf-8', help='Кодировка файла (по умолчанию utf-8)')

    def handle(self, *args, **options):
        file_path = options['file_path']
        delimiter = options['delimiter']
        encoding = options['encoding']

        try:
            with open(file_path, newline='', encoding=encoding) as csvfile:
                reader = csv.DictReader(csvfile, delimiter=delimiter)
                required = {'name', 'price', 'quantity'}
                if not required.issubset(reader.fieldnames):
                    missing = required - set(reader.fieldnames or [])
                    self.stdout.write(self.style.ERROR(f'В CSV не хватает колонок: {", ".join(missing)}'))
                    return

                created = 0
                updated = 0
                with transaction.atomic():
                    for row in reader:
                        name = (row.get('name') or '').strip()
                        description = (row.get('description') or '').strip()
                        price = (row.get('price') or '').strip()
                        quantity = (row.get('quantity') or '').strip()

                        if not name:
                            self.stdout.write(self.style.WARNING('Пропущена строка с пустым именем товара — пропускаем.'))
                            continue

                        try:
                            price_val = float(price)
                        except (ValueError, TypeError):
                            self.stdout.write(self.style.WARNING(f'Неверная цена для товара "{name}": {price} — пропускаем.'))
                            continue

                        try:
                            quantity_val = int(float(quantity))
                        except (ValueError, TypeError):
                            self.stdout.write(self.style.WARNING(f'Неверное количество для товара "{name}": {quantity} — ставим 0.'))
                            quantity_val = 0

                        obj, created_flag = Product.objects.update_or_create(
                            name=name,
                            defaults={
                                'description': description,
                                'price': price_val,
                                'quantity': quantity_val,
                            }
                        )
                        if created_flag:
                            created += 1
                        else:
                            updated += 1

                self.stdout.write(self.style.SUCCESS(f'Импорт завершен. Создано: {created}. Обновлено: {updated}.'))
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'Файл не найден: {file_path}'))