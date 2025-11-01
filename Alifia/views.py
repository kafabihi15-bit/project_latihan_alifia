from django.shortcuts import render, redirect
from Afifah.models import Berita, Kategori, Galeri, Slide, Profil
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User

def beranda(request):

        profil = Profil.objects.all() 
        context = {
        'profil': profil,
        
        }
        return render(request, 'beranda.html', context)

def profil(request):
        query_profil = Profil.objects.filter(aktif=True).order_by('-id')
        context = {
        "judul": "Halaman Profil",
        'profil': query_profil
        
        }
        return render(request, 'beranda.html', context)




def berita(request):
        query_berita = Berita.objects.order_by('-id')
        query_kategori = Kategori.objects.filter(aktif=True).order_by('-id')
        context = {
        "judul": "Halaman Berita",
        'kategori':query_kategori,
        'berita':query_berita,
        
        }
        return render(request, 'berita.html', context)

def kontak(request):
    context = {
        "judul": "Halaman Kontak",
        "isi": "Tentang Universitas Nurul Jadid Kampus Berkeadaban."
    }
    return render(request, 'kontak.html', context)

def galeri(request):
    query_galeri = Galeri.objects.filter(aktif=True).order_by('-id')
    context = {
        "judul": "Halaman Galery",
        'galeri':query_galeri
        
    }
    return render(request, 'galeri.html', context)

def slide(request):
    
    query_slide = Slide.objects.filter(aktif=True).order_by('-id')
    context = {
        "judul": "Halaman Slide",
        'slide':query_slide
    }
    return render(request, 'slide.html', context)




def Pagelogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_obj = User.objects.filter(username = username).first()
        if user_obj is None:
            messages.success(request, 'Username Tidak ditemukan')
            return redirect('login')
        cocokan = authenticate(request, username=username, password=password)
        if cocokan is None:
            messages.success(request, 'Password salah')
            return redirect('login')
        if cocokan is not None:
            login(request, cocokan)
            return redirect('berandaafifah')
        
    context = {
            "judul": "Halaman Login",
    }
    return render(request, 'login.html', context)

def logoutPage(request):
    logout(request)
    return redirect('login')