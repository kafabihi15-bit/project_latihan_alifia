from django.urls import path
from .import views

urlpatterns = [
    path('', views.berandaafifah, name='berandaafifah'),

    path('kategori/', views.kategoriafifah, name='kategoriafifah'),
    path('form-kategori/', views.formkategoriafifah, name='formkategoriafifah'),
    path('edit-kategori/<str:token>', views.editkategoriafifah, name='editkategoriafifah'),
    path('delete-kategori/<str:token>', views.deletekategoriafifah, name='deletekategoriafifah'),

    path('berita/', views.beritaafifah, name='beritaafifah'),
    path('form-berita/', views.formberitaafifah, name='formberitaafifah'),
    path('edit-berita/<str:token>', views.editberitaafifah, name='editberitaafifah'),
    path('delete-berita/<str:token>', views.deleteberitaafifah, name='deleteberitaafifah'),

    path('slide/', views.slideafifah, name='slideafifah'),
    path('form-slide/', views.formslideafifah, name='formslideafifah'),
    path('edit-slide/<str:token>', views.editslideafifah, name='editslideafifah'),
    path('delete-slide/<str:token>', views.deleteslideafifah, name='deleteslideafifah'),

    path('galeri/', views.galeriafifah, name='galeriafifah'),
    path('form-galeri/', views.formgaleriafifah, name='formgaleriafifah'),
    path('edit-galeri/<str:token>', views.editgaleriafifah, name='editgaleriafifah'),
    path('delete-galeri/<str:token>', views.deletegaleriafifah, name='deletegaleriafifah'),


]