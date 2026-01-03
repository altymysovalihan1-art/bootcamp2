
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Task

class TaskAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='12345'
        )
        self.client.login(username='testuser', password='12345')

        self.task = Task.objects.create(
            title='Test task',
            description='Test description',
            is_completed=False
        )

    def test_get_task_list(self):
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_task(self):
        data = {
            'title': 'New task',
            'description': 'New description',
            'is_completed': True
        }
        response = self.client.post('/api/tasks/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_task(self):
        response = self.client.patch(
            f'/api/tasks/{self.task.id}/',
            {'is_completed': True}
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_task(self):
        response = self.client.delete(f'/api/tasks/{self.task.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_filter_completed_tasks(self):
        response = self.client.get('/api/tasks/?status=active')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
