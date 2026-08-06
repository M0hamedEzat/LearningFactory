from django.test import TestCase


class StudentsPageTests(TestCase):
	def test_students_page_renders(self):
		response = self.client.get('/students/')

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, 'Welcome, students')
		self.assertContains(response, 'Using the Learning Factory')
		self.assertContains(response, 'Get trained')
		self.assertContains(response, 'What we do')


class AboutPageTests(TestCase):
	def test_about_page_renders(self):
		response = self.client.get('/about/')

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, 'Eltoukhy Learning Factory')
		self.assertContains(response, 'Faculty and leadership')
		self.assertContains(response, 'When the center is open')
		self.assertContains(response, 'Reach the center')
