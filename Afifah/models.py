from django.db import models
from ckeditor.fields import RichTextField
from django.template.defaultfilters import slugify

class Galeri(models.Model):
    nama_galeri = models.CharField(max_length=200, blank=True, null=True)
    aktif = models.BooleanField(default=True)
    gambar_galeri = models.ImageField(upload_to='gambar/galeri', blank=False, null=True)
    token_galeri = models.CharField(max_length=300, blank=True, null=True)
    tanggal_upload = models.DateTimeField(auto_now_add=True, null=True)
    
    class Meta:
        verbose_name_plural = "Data Galeri"

class Kategori(models.Model):
    nama = models.CharField(max_length=200, blank=True, null=True)
    deskripsi = models. TextField (blank=True, null=True)
    aktif = models.BooleanField(default=True)
    banner_satu = models.ImageField(upload_to='gambar/banner', blank=False, null=True)
    banner_dua = models.ImageField(upload_to='gambar/banner', blank=False, null=True)
    token_kategori = models.CharField(max_length=300, blank=True, null=True)
    slug = models.SlugField(max_length=200, null=True, blank=True, unique=True)

    class Meta:
         verbose_name_plural = "Data Kategori"

    def __str__(self):
        return self.nama
    
    def save(self, *args, **kwargs): # new
        if not self.slug:
            self.slug = slugify(self.nama)
        return super().save(*args, **kwargs)
    
    # def __str__(self):
    #       return '%s, %s' % (self.nama, self.aktif)

    #def__str__(self):
    #    return f"Kategori: {self.nama}, aktif: {self.aktif}"

class Berita(models.Model):
    kategori = models.ForeignKey(Kategori, null=True, blank=True, on_delete=models.SET_NULL)
    judul_berita = models.CharField(max_length=300, blank=True, null=True)
    gambar_berita = models.ImageField(upload_to='gambar/berita', blank=False, null=True)
    isi_berita = RichTextField(max_length=200, blank=True, null=True)
    slug = models.SlugField(max_length=200, blank=True, null=True, unique=True)
    tanggal_upload = models.DateTimeField(auto_now_add=True, null=True)
    token_berita = models.CharField(max_length=300, blank=True, null=True)
     
    class Meta:
         verbose_name_plural = "Data Berita"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul_berita)
        return super().save(*args, **kwargs)


        

class Slide(models.Model):
    teks_awal = models.CharField(max_length=200, blank=True, null=True)
    teks_dua = models.CharField(max_length=200, blank=True, null=True)
    teks_tiga = models.CharField(max_length=200, blank=True,null=True)
    gambar_slide = models.ImageField(upload_to='gambar/slide',blank=False, null=True)
    aktif = models.BooleanField(default=True)
    token_slide = models.CharField(max_length=300, blank=True, null=True)
    
    class Meta:
         verbose_name_plural = "Data Slide"

    
class Profil(models.Model):
    nama = models.CharField(max_length=200, blank=False, null=True)
    pekerjaan = models.CharField(max_length=200, blank=False, null=True)
    email = models.EmailField(max_length=200, blank=False, null=True)
    deskripsi = models.TextField(max_length=500, blank=False, null=True)
    foto_profil = models.ImageField(upload_to='gambar/profil', blank=True, null=True)
    aktif = models.BooleanField(default=True)
    class Meta:
        verbose_name_plural = "Data Profil"


class Kontak(models.Model):
    nama = models.CharField(max_length=200, blank=False, null=True)
    no_whatsup = models.PositiveBigIntegerField(blank=True, null=True,)
    email = models.EmailField(max_length=200,blank=False, null=True)
    subject = models.CharField(max_length=200, blank=False, null=True)
    isi = models.TextField(max_length=200, blank=False, null=True)
    
    class Meta:
         verbose_name_plural = "Data Kontak"



