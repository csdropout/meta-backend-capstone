from django.test import TestCase
from restaurant.models import Menu

class MenuViewTest(TestCase):
    def setUp(self):
        Menu.objects.create(title='Carbonara', price=12, inventory=10)
        Menu.objects.create(title='Apple Pie', price=5, inventory=26)
        Menu.objects.create(title='Caesar Salad', price=8, inventory=50)

    def test_getall(self):
        menu = Menu.objects.all()
        self.assertEqual(str(menu[0]), 'Carbonara : 12.00')
        self.assertEqual(str(menu[1]), 'Apple Pie : 5.00')
        self.assertEqual(str(menu[2]), 'Caesar Salad : 8.00')