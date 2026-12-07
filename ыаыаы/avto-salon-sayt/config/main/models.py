from django.contrib.auth.models import User
from django.db import models

from django.db import models
from django.utils.text import slugify


class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="Mahsulot nomi")
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(verbose_name="Tavsif")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    quantity = models.PositiveIntegerField(default=0, verbose_name="Miqdori")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ["-created_at"]


# class Profile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     bio = models.TextField()
#     image = models.ImageField(upload_to='/profile')
#
#
# class Course(models.Model):
#     title = models.CharField(max_length=200)
#
# class Student(models.Model):
#     name = models.CharField(max_length=100)
#     course = models.ForeignKey(Course, on_delete=models.CASCADE)


# class Subject(models.Model):
#     name = models.CharField(max_length=200)
#
# class Student(models.Model):
#     name = models.CharField(max_length=100)
#     subject = models.ManyToManyField(Subject)













