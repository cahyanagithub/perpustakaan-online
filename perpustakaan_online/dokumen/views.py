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
        kategori_id = self.request.GET.get('kategori')
        if kategori_id:
            queryset = queryset.filter(kategori_id=kategori_id)
        return queryset.order_by('judul')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['kategori_list'] = Kategori.objects.all()
        return context
