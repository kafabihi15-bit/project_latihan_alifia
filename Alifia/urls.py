from django.urls import path
from .import views

urlpatterns = [
    path('', views.beranda, name='home'),
    path('profil', views.profil, name='profile'),
    path('berita', views.berita, name='news'),
    path('kontak', views.kontak, name='contact'),
    path('galeri', views.galeri, name='galery'),
    path('slide', views.slide, name='slide'),
    
    path('login', views.Pagelogin, name='login'),
    path('logout', views.logoutPage, name='logoutPage'),
]