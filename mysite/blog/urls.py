from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.first_page, name='firstpage'),
    path('posts/', views.posts, name='posts'),
    path('posts/<slug:slug>', views.posts_detail, name='post_detail'),
    path('posts/<slug:slug>/thankyou/',views.thankyou, name='thankyou'),
    path('posts/sign_up/page/',views.sign_up.as_view(), name='sign_up_url'),
    path('posts/log_in/page/' ,views.log_in.as_view(), name='log_in_url'),
    path('logout/', auth_views.LogoutView.as_view(next_page='firstpage'), name='logout'),
    path('posts/home/' ,views.home.as_view(), name='home'),
    path('posts/home/favorits/' ,views.All_fav, name='favorite'),
]








