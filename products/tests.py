from django.test import TestCase
from .models import Product
import csv, os

class ImportProductsTest(TestCase):
    def test_import_command(self):
        # Создаем тестовый csv
        csv_content = 'name,description,price,quantity\nTestProd,Desc,12.50,3\n'
        path = os.path.join(os.getcwd(), 'test_products.csv')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(csv_content)

        # Запуск management команды через call_command
        from django.core.management import call_command
        call_command('import_products', path)

        self.assertTrue(Product.objects.filter(name='TestProd').exists())

        os.remove(path)