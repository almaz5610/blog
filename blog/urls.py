from django.urls import path, include

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login", views.login_register, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("home/", views.home, name="home"),
    path('profile/<int:profile_id>/', views.profile, name='profile'),
    path('post/<int:post_id>/', views.post, name='post'),
    path('create/', views.create_post, name='create_post'),
    path('post/<int:post_id>/add_comment/', views.add_comment, name='add_comment'),
    path('post/<int:post_id>/favorite/', views.toggle_favorite, name='toggle_favorite'),
    path('favorites/', views.favorites_list, name='favorites'),
    path('lang/<str:lang>/', views.switch_language, name='switch_language'),
    path("i18n/", include("django.conf.urls.i18n")),
]

