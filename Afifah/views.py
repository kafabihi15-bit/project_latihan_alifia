from django.shortcuts import render, get_object_or_404, redirect
from .models import Berita, Slide, Galeri, Kategori
from . forms import KategoriForm, BeritaForm, SlideForm, GaleriForm
import uuid
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def berandaafifah(request):
        berita = Berita.objects.count()
        slide = Slide.objects.filter(aktif=True).count()
        galeri = Galeri.objects.filter(aktif=True).count()
        context = {
            "judul": "Halaman Beranda Afifah",
            'berita':berita,
            'slide':slide,
            'galeri':galeri,
            'menu':'beranda'
            
        }
        return render(request, 'berandaafifah.html', context)

@login_required(login_url='login')
def kategoriafifah(request):
      kategori = Kategori.objects.order_by('-id')
      context = {
             "judul": "Data Kategori",
             "menu":"kategori",
             "kategori_list":kategori
             }
      return render(request, 'kategoriafifah.html', context)

@login_required(login_url='login')
def formkategoriafifah(request):
      if request.method == "POST":
            tokenkategori = str(uuid.uuid4())
            datadeskripsi = request.POST.get('deskripsi')

            form = KategoriForm(request.POST, request.FILES) # Ambil data dari request
            if form.is_valid(): # Validasi form
                  kategori = form.save(commit=False)
                  kategori.token_kategori = tokenkategori 
                  kategori.deskripsi = datadeskripsi
                  kategori.save()
                  return redirect('kategoriafifah') # Redirect ke halaman kategori setelah menyimpan
      else:
            form = KategoriForm() # Tampilkan form kosong jika GET request
      context = {
            "judul": "Form Kategori",
            "menu": "kategori",
            "form": form
      }
      return render(request, 'formkategoriafifah.html', context)

@login_required(login_url='login')
def editkategoriafifah(request, token):
      kategori = get_object_or_404(Kategori, token_kategori=token)
      if request.method == "POST":
            datadeskripsi = request.POST.get('deskripsi')
            form = KategoriForm(request.POST, request.FILES, instance=kategori)
            if form.is_valid():
                  kategoriedit = form.save(commit=False)
                  kategoriedit.deskripsi = datadeskripsi
                  kategoriedit.save()
                  return redirect('kategoriafifah') # Redirect ke halaman daftar kategori
      else:
            form = KategoriForm(instance=kategori)
      context = {
            "judul": "Form Edit Kategori",
            "menu": "kategori",
            "form": form,
            'kategori':kategori
      }
      return render(request, 'formkategoriafifah.html', context)

@login_required(login_url='login')
def deletekategoriafifah(request, token):
      kategori = get_object_or_404(Kategori, token_kategori=token)
      if request.method == 'POST':
            kategori.delete()
            return redirect('kategoriafifah')
      return redirect('kategoriafifah')

@login_required(login_url='login')
def beritaafifah(request):
      berita = Berita.objects.order_by('-id')
      context = {
             "judul": "Data Berita",
             "menu":"berita",
             "berita_list":berita
             }
      return render(request, 'beritaafifah.html', context)

@login_required(login_url='login')
def formberitaafifah(request):
      if request.method == "POST":
            tokenberita = str(uuid.uuid4())
            

            form = BeritaForm(request.POST, request.FILES) # Ambil data dari request
            if form.is_valid(): # Validasi form
                  berita = form.save(commit=False)
                  berita.token_berita = tokenberita 
                  berita.save()
                  return redirect('beritaafifah') # Redirect ke halaman berita setelah menyimpan
      else:
            form = BeritaForm() # Tampilkan form kosong jika GET request
      context = {
            "judul": "Form Berita",
            "menu": "berita",
            "form": form
      }
      return render(request, 'formberitaafifah.html', context)

@login_required(login_url='login')
def editberitaafifah(request, token):
      berita = get_object_or_404(Berita, token_berita=token)
      if request.method == "POST":
            
            form = BeritaForm(request.POST, request.FILES, instance=berita)
            if form.is_valid():
                  form.save()
                 
                  return redirect('beritaafifah') # Redirect ke halaman daftar berita
      else:
            form = BeritaForm(instance=berita)
      context = {
            "judul": "Form Edit Berita",
            "menu": "berita",
            "form": form,
            'berita':berita
      }
      return render(request, 'formberitaafifah.html', context)

@login_required(login_url='login')
def deleteberitaafifah(request, token):
      berita = get_object_or_404(Berita, token_berita=token)
      if request.method == 'POST':
            berita.delete()
            return redirect('beritaafifah')
      return redirect('beritaafifah')

@login_required(login_url='login')
def slideafifah(request):
      slide = Slide.objects.order_by('-id')
      context = {
             "judul": "Data Slide",
             "menu":"slide",
             "slide_list":slide
             }
      return render(request, 'slideafifah.html', context)

@login_required(login_url='login')
def formslideafifah(request):
      if request.method == "POST":
            tokenslide = str(uuid.uuid4())
            datadeskripsi = request.POST.get('deskripsi')

            form = SlideForm(request.POST, request.FILES) # Ambil data dari request
            if form.is_valid(): # Validasi form
                  slide = form.save(commit=False)
                  slide.token_slide = tokenslide 
                  slide.deskripsi = datadeskripsi
                  slide.save()
                  return redirect('slideafifah') # Redirect ke halaman slide setelah menyimpan
      else:
            form = SlideForm() # Tampilkan form kosong jika GET request
      context = {
            "judul": "Form Slide",
            "menu": "slide",
            "form": form
      }
      return render(request, 'formslideafifah.html', context)

@login_required(login_url='login')
def editslideafifah(request, token):
      slide = get_object_or_404(Slide, token_slide=token)
      if request.method == "POST":
            datadeskripsi = request.POST.get('deskripsi')
            form = SlideForm(request.POST, request.FILES, instance=slide)
            if form.is_valid():
                  slideedit = form.save(commit=False)
                  slideedit.deskripsi = datadeskripsi
                  slideedit.save()
                  return redirect('slideafifah') # Redirect ke halaman daftar slide
      else:
            form = SlideForm(instance=slide)
      context = {
            "judul": "Form Edit Slide",
            "menu": "slide",
            "form": form,
            'slide':slide
      }
      return render(request, 'formslideafifah.html', context)

@login_required(login_url='login')
def deleteslideafifah(request, token):
      slide = get_object_or_404(Slide, token_slide=token)
      if request.method == 'POST':
            slide.delete()
            return redirect('slideafifah')
      return redirect('slideafifah')

@login_required(login_url='login')
def galeriafifah(request):
      galeri = Galeri.objects.order_by('-id')
      context = {
             "judul": "Data Galeri",
             "menu":"galeri",
             "galeri_list":galeri
             }
      return render(request, 'galeriafifah.html', context)

@login_required(login_url='login')
def formgaleriafifah(request):
      if request.method == "POST":
            tokengaleri = str(uuid.uuid4())
            datadeskripsi = request.POST.get('deskripsi')

            form = GaleriForm(request.POST, request.FILES) # Ambil data dari request
            if form.is_valid(): # Validasi form
                  galeri = form.save(commit=False)
                  galeri.token_galeri = tokengaleri 
                  galeri.deskripsi = datadeskripsi
                  galeri.save()
                  return redirect('galeriafifah') # Redirect ke halaman galeri setelah menyimpan
      else:
            form = GaleriForm() # Tampilkan form kosong jika GET request
      context = {
            "judul": "Form Galeri",
            "menu": "galeri",
            "form": form
      }
      return render(request, 'formgaleriafifah.html', context)

@login_required(login_url='login')
def editgaleriafifah(request, token):
      galeri = get_object_or_404(Galeri, token_galeri=token)
      if request.method == "POST":
            datadeskripsi = request.POST.get('deskripsi')
            form = GaleriForm(request.POST, request.FILES, instance=galeri)
            if form.is_valid():
                  galeriedit = form.save(commit=False)
                  galeriedit.deskripsi = datadeskripsi
                  galeriedit.save()
                  return redirect('galeriafifah') # Redirect ke halaman daftar galeri
      else:
            form = GaleriForm(instance=galeri)
      context = {
            "judul": "Form Edit Galeri",
            "menu": "galeri",
            "form": form,
            'galeri':galeri
      }
      return render(request, 'formgaleriafifah.html', context)

@login_required(login_url='login')
def deletegaleriafifah(request, token):
      galeri = get_object_or_404(Galeri, token_galeri=token)
      if request.method == 'POST':
            galeri.delete()
            return redirect('galeriafifah')
      return redirect('galeriafifah')