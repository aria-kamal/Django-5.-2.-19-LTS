from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, 
    DetailView, 
    FormView
    )
from .models import Artikel
from .forms import ArtikelForm


class ArtikelFormView(FormView):
    form_class = ArtikelForm
    template_name = 'blog/create.html'
    # success_url = '/blog/all'
    success_url = reverse_lazy('blog:list_penulis', kwargs={'penulis': 'all'})
    extra_context = {
        'page_title': "Tambah Artikel",
    }

    def get_context_data(self, *args, **kwargs):
        kwargs.update(self.extra_context)
        return super().get_context_data(*args, **kwargs)

    
    def form_valid(self, form):
        form.save()
        print(form.cleaned_data)
        return super().form_valid(form)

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