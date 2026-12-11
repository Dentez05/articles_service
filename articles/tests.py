from django.test import TestCase
from rest_framework.test import APITestCase

from .models import Article

VALID = {
    "title": "Новая статья",
    "author": "Иван",
    "text": "Достаточно длинный текст статьи.",
}


class ArticlePagesTests(TestCase):
    def setUp(self):
        self.article = Article.objects.create(
            title="Тестовая статья", author="Автор",
            text="Текст тестовой статьи для проверки.",
        )

    def test_list_page(self):
        for url in ("/articles", "/articles/"):
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, "Тестовая статья")

    def test_detail_page(self):
        response = self.client.get(f"/articles/{self.article.pk}")
        self.assertContains(response, "Текст тестовой статьи для проверки.")

    def test_create_page_opens(self):
        self.assertEqual(self.client.get("/articles/create").status_code, 200)

    def test_create_article(self):
        response = self.client.post("/articles/create", VALID)
        article = Article.objects.get(title="Новая статья")
        self.assertRedirects(response, article.get_absolute_url())

    def test_create_invalid_article(self):
        data = dict(VALID, title="")
        response = self.client.post("/articles/create", data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Article.objects.count(), 1)

    def test_edit_page_opens(self):
        response = self.client.get(f"/articles/{self.article.pk}/edit")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Тестовая статья")

    def test_edit_article(self):
        url = f"/articles/{self.article.pk}/edit"
        response = self.client.post(url, dict(VALID, title="Изменённый заголовок"))
        self.assertEqual(response.status_code, 302)
        self.article.refresh_from_db()
        self.assertEqual(self.article.title, "Изменённый заголовок")

    def test_edit_missing_article(self):
        self.assertEqual(self.client.get("/articles/9999/edit").status_code, 404)


class ArticleAPITests(APITestCase):
    def setUp(self):
        self.article = Article.objects.create(
            title="Тестовая статья", author="Автор", text="Текст тестовой статьи."
        )

    def test_list(self):
        response = self.client.get("/api/articles")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_create(self):
        response = self.client.post("/api/articles", VALID, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Article.objects.count(), 2)

    def test_create_invalid(self):
        response = self.client.post("/api/articles", {"title": ""}, format="json")
        self.assertEqual(response.status_code, 400)

    def test_retrieve(self):
        response = self.client.get(f"/api/articles/{self.article.pk}")
        self.assertEqual(response.json()["title"], "Тестовая статья")

    def test_update(self):
        response = self.client.put(f"/api/articles/{self.article.pk}", VALID, format="json")
        self.assertEqual(response.status_code, 200)
        self.article.refresh_from_db()
        self.assertEqual(self.article.title, "Новая статья")

    def test_partial_update(self):
        response = self.client.patch(
            f"/api/articles/{self.article.pk}", {"title": "Только заголовок"}, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.article.refresh_from_db()
        self.assertEqual(self.article.title, "Только заголовок")

    def test_delete(self):
        response = self.client.delete(f"/api/articles/{self.article.pk}")
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Article.objects.count(), 0)
