from django.shortcuts import render, redirect
from django.views.generic.base import TemplateView, RedirectView, View
# Create your views here.

from . models import Instagram
from . forms import InstagramForm

class SosmedSubList:
    def get_list_data(self, get_request):
        if len(get_request) == 0:
            return Instagram.objects.all()
        if 'content-filter' in get_request:
            nilai_filter = get_request.get('content-filter')
            return Instagram.objects.filter(content=nilai_filter)
        return Instagram.objects.none()


class SosmedListView(SosmedSubList, TemplateView):
    """docstring for SosmedListView"""
    template_name = "sosmed/list.html"

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        list_akun = self.get_list_data(self.request.GET)
        list_content = Instagram.objects.values_list('content', flat=True).distinct()
        context.update({
            'page_title': 'Sosial Media memakai Class-based view',
            'semua_akun': list_akun,
            'list_content': list_content,
        })
        return context

class SosmedDeleteView(RedirectView):
    pattern_name = 'sosmed:list'
    permanent = False
    query_string = False

    def get_redirect_url(self, *args, **kwargs):
        delete_id = kwargs.get('delete_id')
        if delete_id is not None:
            Instagram.objects.filter(id=delete_id).delete()
        kwargs.pop('delete_id', None)
        return super().get_redirect_url(*args, **kwargs)

class SosmedFormView(View):
    template_name = 'sosmed/create.html'
    mode = None

    def get(self, *args, **kwargs):
        if self.mode == 'update':
            akun_update = Instagram.objects.get(id=kwargs['update_id'])
            data = {
                'nama_depan': akun_update.nama_depan,
                'nama_belakang': akun_update.nama_belakang,
                'username': akun_update.username,
                'content': akun_update.content,
            }
            form = InstagramForm(initial=data, instance=akun_update)
            page_title = 'Update akun'
        else:
            form = InstagramForm()
            page_title = 'Tambah akun'

        context = {
            'page_title': page_title,
            'akun_form': form,
        }
        return render(self.request, self.template_name, context)

    def post(self, *args, **kwargs):
        if 'update_id' in kwargs:
            akun_update = Instagram.objects.get(id=kwargs['update_id'])
            form = InstagramForm(self.request.POST, instance=akun_update)
        else:
            form = InstagramForm(self.request.POST)

        if form.is_valid():
            form.save()
            return redirect('sosmed:list')

        context = {
            'page_title': 'Update akun' if 'update_id' in kwargs else 'Tambah akun',
            'akun_form': form,
        }
        return render(self.request, self.template_name, context)