from django.core.management.base import BaseCommand

from articles.models import Article


class Command(BaseCommand):
    help = "Создаёт несколько тестовых статей"

    def handle(self, *args, **options):
        samples = [
            ("Первая статья",
             "Быков Денис",
             "Привет! Это первая статья в новом сервисе публикаций на Django. "
             "Здесь можно читать, создавать и редактировать статьи."),
            ("Что такое MTV в Django",
             "Быков Денис",
             "Django использует схему Model-Template-View: модель хранит данные, "
             "шаблон отвечает за внешний вид, а представление связывает их между собой."),
            ("Как работают формы в Django",
             "Быков Денис",
             "ModelForm строится по модели: он сам создаёт поля, проверяет данные и "
             "сохраняет объект в базу. Одна и та же форма подходит и для создания, "
             "и для редактирования."),
        ]
        for title, author, text in samples:
            Article.objects.get_or_create(
                title=title, defaults={"author": author, "text": text}
            )
        self.stdout.write(self.style.SUCCESS("Тестовые статьи созданы"))
