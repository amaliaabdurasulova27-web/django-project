from django.contrib import admin
from .models import Category, ContentGames, Comment, Profile

# Register your models here.
admin.site.register(Category)
admin.site.register(ContentGames)
admin.site.register(Comment)
admin.site.register(Profile)
