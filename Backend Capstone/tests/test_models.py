from django.test import TestCase
from restaurant.models import Menu

class MenuTest(TestCase):
    def setUp(self):
        Menu.objects.create(title='Ice Cream', price=3, inventory=100)
        Menu.objects.create(title='Apple Pie', price=4, inventory=12)

    def test_get_item(self):
        icecream = Menu.objects.get(id=1)
        self.assertEqual(str(icecream), 'Ice Cream : 3.00')

        pie = Menu.objects.get(id=2)
        self.assertEqual(str(pie), 'Apple Pie : 4.00')