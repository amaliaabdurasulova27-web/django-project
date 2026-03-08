from django.contrib.auth.models import User
from django.db import models
from django.core.validators import FileExtensionValidator
from django.urls import reverse


# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название категории')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category', kwargs={'pk': self.pk})

    class Meta:
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'


class ContentGames(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название контента')
    description = models.TextField(verbose_name='Описание контента')
    photo = models.ImageField(upload_to='photos/', null=True, blank=True, verbose_name='Фото контента')
    video = models.FileField(upload_to='videos/',
                             validators=[
                                 FileExtensionValidator(allowed_extensions=['mp4', 'mkv', 'mov', 'avi', 'webM'])],
                             verbose_name='Видео контента')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата изминения')
    category = models.ManyToManyField(Category, verbose_name='Категория контента')
    developer = models.CharField(max_length=100, verbose_name='Разработчик')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('content', kwargs={'pk': self.pk})

    class Meta:
        verbose_name = 'Контент'
        verbose_name_plural = 'Контенты пользователей'


class Comment(models.Model):
    text = models.CharField(max_length=350, verbose_name='Введите текст коментаря')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор')
    content = models.ForeignKey(ContentGames, on_delete=models.CASCADE, verbose_name='Контент')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата изминения')

    def __str__(self):
        return f'Коментарий от {self.author} на контент {self.content.name}'

    class Meta:
        verbose_name = 'Коментарий'
        verbose_name_plural = 'Коментарии'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    photo = models.ImageField(upload_to='profiles/', verbose_name='Фото профиля', null=True, blank=True)
    about = models.CharField(max_length=350, verbose_name='О профиле', null=True, blank=True)

    def get_photo(self):
        if self.photo:
            try:
                return self.photo.url
            except:
                return 'https://i.pinimg.com/originals/5f/91/41/5f91413c8a9e766a5139c6cfe5caa837.jpg?nii=t'
        else:
            return 'https://i.pinimg.com/originals/5f/91/41/5f91413c8a9e766a5139c6cfe5caa837.jpg?nii=t'

    def str(self):
        return f'Профиль пользователя {self.user.username}'

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'


