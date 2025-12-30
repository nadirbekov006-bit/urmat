from django.db import models

# Create your models here.

class Autor(models.Model):
    first_name = models.CharField("ФИО", max_length=100)
    birth_date = models.DateField("Дата рождения", null=True, blank=True)
    biography = models.TextField("Авто биографиа")

    def __str__(self):
        return self.first_name


    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"


class Book(models.Model):
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", null=True, blank=True)
    publication_year = models.DateField("Год издания", null=True, blank=True)
    author = models.ForeignKey(Autor, on_delete=models.CASCADE, verbose_name="Автор")

    def __str__(self):
        return self.title


    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"


class Tools(models.Model):
    full_name = models.CharField("ФИО", max_length=300)
    nickname = models.CharField("Никнейм", max_length=100)
    text = models.TextField("Текст отзыва", blank=True)
   
 
    books = models.ManyToManyField(Book, related_name='tools', verbose_name="Книги")

    def __str__(self):
        return f"Отзыв от {self.nickname}"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
