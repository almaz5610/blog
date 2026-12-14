from django.db import models
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

# Create your models here.
class Profile(models.Model):
    class Gender(models.TextChoices):
        MALE = 'M', _('Male')
        FEMALE = 'F', _('Female')
        OTHER = 'O', _('Other')

    id = models.AutoField(primary_key=True, verbose_name="ID profile")
    user123 = models.OneToOneField(User, on_delete=models.CASCADE, blank=True, null=True, verbose_name="user12345")
    login = models.CharField(max_length=50, verbose_name="login")
    password = models.CharField(max_length=50, verbose_name="password")
    mail = models.CharField(max_length=100, verbose_name="mail")
    nickname = models.CharField(max_length=50, verbose_name="nickname")
    picture = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Profilepicture")
    birthday = models.DateField(blank=True, null=True, verbose_name="date of birth")
    gender = models.CharField(max_length=1, choices=Gender.choices, default=Gender.OTHER, verbose_name=_("Gender"))
    registrationDate = models.DateField(auto_now_add=True, verbose_name="registration date")

    def __str__(self):
        return self.nickname

    def recent_profile(self):
        return self.registrationDate >= timezone.now().date() - timedelta(days=30)

    def info(self):
        return {field.name: getattr(self, field.name) for field in self._meta.get_fields() if not field.many_to_many and not field.one_to_many}


class Post(models.Model):
    id = models.AutoField(primary_key=True, verbose_name="ID post")
    topic = models.CharField(max_length=200, verbose_name="post topic")
    text = models.CharField(max_length=10000, verbose_name="post text")
    author = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='posts', verbose_name="post author")
    date = models.DateTimeField(auto_now_add=True, verbose_name="post date")
    favorites = models.ManyToManyField(User, related_name='favorite_posts', blank=True)

    def __str__(self):
        return self.topic

    def info(self):
        return {field.name: getattr(self, field.name) for field in self._meta.get_fields() if not field.many_to_many and not field.one_to_many}


class Comment(models.Model):
    id = models.AutoField(primary_key=True, verbose_name="ID comment")
    text = models.CharField(max_length=200, verbose_name="comment text")
    author = models.ForeignKey(Profile, on_delete=models.CASCADE, verbose_name="comment author")
    date = models.DateTimeField(auto_now_add=True, verbose_name="comment date")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', null=True, blank=True, verbose_name="comment post")
    parent_comment = models.ForeignKey('self', on_delete=models.CASCADE, related_name='replies', null=True, blank=True, verbose_name="parent comment")

    def __str__(self):
        return self.text

    def info(self):
        return {field.name: getattr(self, field.name) for field in self._meta.get_fields() if not field.many_to_many and not field.one_to_many}

