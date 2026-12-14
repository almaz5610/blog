from django.contrib import admin

from .models import Profile
from .models import Post
from .models import Comment

# Register your models here.

#admin.site.register(Profile)
#admin.site.register(Post)
#admin.site.register(Comment)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    readonly_fields = ('registrationDate',)
    search_fields = ('nickname', 'mail')
    list_filter = ('gender', 'registrationDate',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    readonly_fields = ('date',)
    search_fields = ('topic', 'text', 'author__nickname')
    list_filter = ('author', 'date')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    readonly_fields = ('date',)
    search_fields = ('text', 'author__nickname')
    list_filter = ('author', 'date')

