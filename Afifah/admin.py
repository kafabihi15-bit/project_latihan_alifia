from django.contrib import admin

from .models import Kategori, Berita, Kontak, Profil, Slide, Galeri

@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display=('id','nama','aktif','banner_satu', 'banner_dua')
    prepopulated_fields= {"slug":("nama",)}

@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display=('id','judul_berita','gambar_berita')
    prepopulated_fields= {"slug":("judul_berita",)}

@admin.register(Slide)
class SlideAdmin(admin.ModelAdmin):
    list_display=('id','teks_awal', 'teks_dua', 'teks_tiga', 'gambar_slide')
    
@admin.register(Kontak)
class KontakAdmin(admin.ModelAdmin):
    list_display=('id','nama', 'no_whatsup', 'email', 'subject', 'isi')

@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display=('id','nama', 'pekerjaan', 'email', 'foto_profil')

    
@admin.register(Galeri)
class GaleriAdmin(admin.ModelAdmin):
    list_display=('id', 'nama_galeri', 'aktif', 'gambar_galeri')


