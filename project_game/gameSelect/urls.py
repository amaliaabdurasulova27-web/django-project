from django.urls import path
from .views import *
#пути на страницы сайта
urlpatterns = [
    path('', main_page, name='main'),
    path('category/<int:pk>/', content_by_category, name='category'),
    path('content/<int:pk>/', content_detail, name='content'),
    path('login/', login_user_view, name='login'),
    path('logout/', logout_user_view, name='logout'),
    path('registration/', register_user_view, name='register'),
    path('comment_save/<int:pk>/', comment_save, name='comment_save'),
    path('comment_update/<int:pk>/', CommentUpdateView.as_view(), name='comment_update'),
    path('comment_delete/<int:pk>/', comment_delete_view, name='comment_delete'),
    path('profile/<int:pk>/', profile_user_view, name='profile'),
    path('change_profile_data', change_user_profile_view, name='change_profile'),
    path('change_password_user/<int:pk>/', change_password_view, name='change_password'),
]