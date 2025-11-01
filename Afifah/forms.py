from django import forms
from .models import Kategori, Berita, Slide, Galeri

class KategoriForm(forms.ModelForm):
    class Meta:
        model = Kategori
        fields = ['nama', 'aktif', 'banner_satu','banner_dua']
        widgets = {
            'nama': forms.TextInput(attrs={
            'class': 'form-input mt-1 block w-full rounded-md border border-gray-300 focus:border-blue-500 focus:ring focus:ring-blue-200 py-2',
            'placeholder': 'Masukkan nama kategori',
            'required': True,
        }),
        'aktif': forms.CheckboxInput(attrs={
            'class': 'form-checkbox h-6 w-6 text-blue-600 focus:ring focus:ring-blue-200',
        }),
        'banner_satu':forms.ClearableFileInput(attrs={
            'class': 'file-input mt-1 block w-full text-gray-700 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200 py-2',
        }),
        'banner_dua':forms.ClearableFileInput(attrs={
            'class': 'file-input mt-1 block w-full text-gray-700 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200 py-2',
        }),
    }
    labels = {
        'nama': 'Nama Kategori',
        'aktif': 'Status Aktif',
        'banner_satu': 'Banner Satu',
        'banner_dua': 'Banner Dua',
    }

class BeritaForm(forms.ModelForm):
    class Meta:
        model = Berita
        fields = ['kategori', 'judul_berita', 'gambar_berita','isi_berita']
        widgets = {
            'kategori': forms.Select(attrs={
            'class': 'form-input mt-1 block w-full rounded-md border border-gray-300 focus:border-blue-500 focus:ring focus:ring-blue-200 py-2',
            'required': True,
        }),

        'judul_berita': forms.TextInput(attrs={
            'class': 'form-input mt-1 block w-full rounded-md border border-gray-300 focus:border-blue-500 focus:ring focus:ring-blue-200 py-2',
            'placeholder': 'Masukkan Judul Berita',
            'required': True,
        }),
        
        'gambar_berita':forms.ClearableFileInput(attrs={
            'class': 'file-input mt-1 block w-full text-gray-700 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200 py-2',
        }),
       
    }
        
class GaleriForm(forms.ModelForm):
    class Meta:
        model = Galeri
        fields = ['nama_galeri', 'aktif', 'gambar_galeri']
        widgets = {
            'nama_galeri': forms.TextInput(attrs={
            'class': 'form-input mt-1 block w-full rounded-md border border-gray-300 focus:border-blue-500 focus:ring focus:ring-blue-200 py-2',
            'placeholder': 'Masukkan Nama Galeri',
            'required': True,
        }),
        
        'aktif': forms.CheckboxInput(attrs={
            'class': 'form-checkbox h-6 w-6 text-blue-600 focus:ring focus:ring-blue-200',
        }),
        
        'gambar_galeri':forms.ClearableFileInput(attrs={
            'class': 'file-input mt-1 block w-full text-gray-700 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200 py-2',
        }),

         
       
    }
        
class SlideForm(forms.ModelForm):
    class Meta:
        model = Slide
        fields = ['teks_awal', 'teks_dua', 'teks_tiga','gambar_slide', 'aktif']
        widgets = {
            'teks_awal': forms.TextInput(attrs={
            'class': 'form-input mt-1 block w-full rounded-md border border-gray-300 focus:border-blue-500 focus:ring focus:ring-blue-200 py-2',
            'placeholder': 'Masukkan Teks Awal',
            'required': True,
        }),

        'teks_dua': forms.TextInput(attrs={
            'class': 'form-input mt-1 block w-full rounded-md border border-gray-300 focus:border-blue-500 focus:ring focus:ring-blue-200 py-2',
            'placeholder': 'Masukkan Teks Dua',
            'required': True,
        }),

         'teks_tiga': forms.TextInput(attrs={
            'class': 'form-input mt-1 block w-full rounded-md border border-gray-300 focus:border-blue-500 focus:ring focus:ring-blue-200 py-2',
            'placeholder': 'Masukkan Teks Tiga',
            'required': True,
        }),
        
        'gambar_slide':forms.ClearableFileInput(attrs={
            'class': 'file-input mt-1 block w-full text-gray-700 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200 py-2',
        }),

         'aktif': forms.CheckboxInput(attrs={
            'class': 'form-checkbox h-6 w-6 text-blue-600 focus:ring focus:ring-blue-200',
        }),
       
    }