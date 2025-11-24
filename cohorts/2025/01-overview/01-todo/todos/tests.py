from django.test import TestCase
from django.urls import reverse
from todos.models import Todo
from django.utils import timezone


class TodoModelTests(TestCase):
    def test_create_todo(self):
        t = Todo.objects.create(title='Test task', description='x')
        self.assertEqual(Todo.objects.count(), 1)
        self.assertEqual(t.title, 'Test task')


class TodoViewTests(TestCase):
    def test_home_empty(self):
        resp = self.client.get(reverse('todos:home'))
        self.assertEqual(resp.status_code, 200)

    def test_create_and_list(self):
        resp = self.client.post(reverse('todos:create'), {'title': 'New', 'description': 'd'})
        self.assertEqual(Todo.objects.count(), 1)
        resp = self.client.get(reverse('todos:home'))
        self.assertContains(resp, 'New')

    def test_toggle_resolved(self):
        t = Todo.objects.create(title='ToToggle')
        self.client.get(reverse('todos:toggle', args=(t.pk,)))
        t.refresh_from_db()
        self.assertTrue(t.resolved)
