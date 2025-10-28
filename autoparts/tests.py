from rest_framework import status
from rest_framework.test import APITestCase

from django.contrib.auth import get_user_model
from django.test import override_settings

from .models import AutoPart


class AutopartsAPITestCase(APITestCase):
    """API tests for the AutoPart endpoints.

    - Uses an in-memory sqlite DB so tests don't require Postgres.
    - Creates a superuser and force-authenticates to bypass permission checks.
    """

    def setUp(self):
        User = get_user_model()
        self.superuser = User.objects.create_superuser(username='admin', password='pass')
        self.client.force_authenticate(user=self.superuser)

    def __get_detail_url(self, part_id):
        return f'/api/autoparts/{part_id}/'

    def test_create_and_list_autopart(self):
        payload = {
            'name': 'Farol dianteiro',
            'description': 'Produto original, compatível com diversos modelos.',
            'quantity': 49,
            'price': '206.37',
        }

        # Create
        url = '/api/autoparts/'
        resp = self.client.post(url, data=payload, format='json')
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        created_id = resp.data.get('id')

        # List
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertTrue(any(item['id'] == created_id for item in resp.data))

    def test_retrieve_autopart(self):
        # create directly
        part = AutoPart.objects.create(
            name='Filtro de óleo',
            description='Óleo de filtro de motor',
            quantity=5,
            price='35.00',
        )

        # retrieve
        resp = self.client.get(self.__get_detail_url(part.id))
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.data['name'], 'Filtro de óleo')

    def test_update_autopart(self):
        # create directly
        part = AutoPart.objects.create(
            name='Alternador',
            description='Peça automotiva de alta durabilidade e desempenho.',
            quantity=27,
            price='436.63',
        )

        # update
        update_payload = {
            'name': 'Alternador trifásico',
            'description': part.description,
            'quantity': 7,
            'price': '15.00',
        }
        resp = self.client.put(self.__get_detail_url(part.id), data=update_payload, format='json')
        self.assertIn(resp.status_code, (status.HTTP_200_OK, status.HTTP_202_ACCEPTED))
        part.refresh_from_db()
        self.assertEqual(part.name, 'Alternador trifásico')

    def test_delete_autopart(self):
        # create directly
        part = AutoPart.objects.create(
            name='Pastilha de freio',
            description='Recomendado para veículos de passeio e utilitários.',
            quantity=23,
            price='1658.5',
        )

        # delete
        resp = self.client.delete(self.__get_detail_url(part.id))
        self.assertIn(resp.status_code, (status.HTTP_204_NO_CONTENT, status.HTTP_202_ACCEPTED))
        self.assertFalse(AutoPart.objects.filter(id=part.id).exists())
