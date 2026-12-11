from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Artikel

class ArtikelDetailView(DetailView):
    model = Artikel
    extra_context = {
        'page_title': 'Detail Artikel',
    }

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        slug = self.kwargs.get('slug')
        context['artikel_lain'] = self.model.objects.exclude(slug=slug)
        return context

class ArtikelListView(ListView):
    model = Artikel
    ordering = ['judul']
    # paginate_by = 2
    extra_context = {
        'page_title': 'Blog',
    }

    def get_queryset(self):
        queryset = super().get_queryset()
        penulis = self.kwargs.get('penulis')
        if penulis and penulis != 'all':
            queryset = queryset.filter(penulis__iexact=penulis)
        return queryset

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        context['penulis_aktif'] = self.kwargs.get('penulis')
        context.update(self.extra_context)
        return context