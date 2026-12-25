from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from restaurant.models import Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(TestCase):

    def setUp(self):
        self.client = APIClient()

        user = User.objects.create_user(
            username="testuser",
            password="testpassword"
        )
        self.client.force_authenticate(user=user)
        
        Menu.objects.create(
            title="IceCream", price=80, inventory=100
        )
        Menu.objects.create(
            title="Pizza", price=15, inventory=50
        )
        Menu.objects.create(
            title="Pasta", price=12, inventory=30
        )

    def test_getall(self):
        items = Menu.objects.all()
        serializer = MenuSerializer(items, many=True)

        response = self.client.get('/restaurant/menu/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), serializer.data)