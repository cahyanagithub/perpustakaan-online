# dokumen/views.py
from django.shortcuts import render
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .models import Dokumen, Kategori

@method_decorator(login_required, name='dispatch')
class DokumenListView(ListView):
    model = Dokumen
    template_name = 'dokumen/home.html'
    context_object_name = 'dokumen_list'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # 1. Filter berdasarkan Kategori (jika dipilih)
        kategori_id = self.request.GET.get('kategori')
        if kategori_id:
            queryset = queryset.filter(kategori_id=kategori_id)
            
        # 2. Filter berdasarkan Pencarian (jika ada query 'q')
        query = self.request.GET.get('q')
        if query:
            # Mencari dokumen yang judulnya mengandung kata kunci (case-insensitive)
            queryset = queryset.filter(judul__icontains=query)

        return queryset.order_by('judul')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Tambahkan daftar kategori untuk menu sidebar
        context['kategori_list'] = Kategori.objects.all()
        
        # Simpan kembali query pencarian ke konteks untuk ditampilkan di input form
        context['search_query'] = self.request.GET.get('q', '')
        
        # Simpan kembali ID kategori terpilih untuk mempertahankan status filter
        context['selected_kategori'] = self.request.GET.get('kategori', '')
        
        return context