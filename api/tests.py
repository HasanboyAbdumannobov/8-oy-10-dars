from django.contrib.auth.models import User
from rest_framework.test import APITestCase


from rest_framework.authtoken.models import Token

from rest_framework import status


from .models import Category, Book




class BookTest(APITestCase):
    
    def setUp(self):
        
        self.user = User.objects.create_user(username='ali', password='1234')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        

        self.category = Category.objects.create(name='Badiiiy')



        Book.objects.create(
            category=self.category,
            title='ptyhon',
            price=5000
        )
        
        

        Book.objects.create(
            category=self.category,
            title='django',
            price=6000
        )
        
        

    def test_all_books(self):
        response = self.client.get('/api/books/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']))