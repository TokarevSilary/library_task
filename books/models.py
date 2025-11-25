# coding=utf-8

from django.db import models
from django.utils.text import slugify


class Book(models.Model):
    name = models.CharField(u'Название', max_length=64)
    author = models.CharField(u'Автор', max_length=64)
    pub_date = models.DateField(u'Дата публикации')
    # slug = models.SlugField(blank=True, null=True)
    # def save(self, *args, **kwargs):
    #     if not self.slug:
    #         self.slug = slugify(self.name)
    #     super().save(*args, **kwargs)
    def __str__(self):
        return self.name + " " + self.author
