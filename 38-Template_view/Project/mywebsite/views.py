from django.shortcuts import render
from django.views.generic.base import TemplateView

# iheritance dari TemplateResponseMixin
# ContextMixin
# View

class IndexView(TemplateView):
	pass

class ParameterView(TemplateView):
    template_name = "parameter.html"

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(**kwargs)
        context["judul"] = "Halaman Parameter"
        context["penulis"] = "Anonim"
        context["parameter"] = kwargs.get("parameter", "")
        return context

class ContextView(TemplateView):
    template_name = 'context.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['judul'] = 'Home Context'
        context['penulis'] = 'Ujang'
        return context