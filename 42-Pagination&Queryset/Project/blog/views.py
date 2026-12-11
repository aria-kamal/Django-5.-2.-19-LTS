from django.shortcuts import render

# Create your views here.
from django.views.generic import ListView
from .models import Artikel

class ArtikelListView(ListView):
    model = Artikel
    ordering = ['judul']
    paginate_by = 2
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


def index(request):
	context = {
		'page_title': 'Blog',
	}
	return render(request, 'blog/index.html', context)