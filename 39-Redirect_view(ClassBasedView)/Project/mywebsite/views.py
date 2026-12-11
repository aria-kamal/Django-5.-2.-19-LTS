from django.views.generic.base import RedirectView, TemplateView


class HomeView(RedirectView):
    pattern_name = 'index'


class HomeUserView(TemplateView):
	template_name = 'index.html'

	def get_context_data(self, *args, **kwargs):
		print(kwargs)
		if self.request.GET.__contains__('tipe'):
			kwargs['tipe'] = self.request.GET('tipe')
		print(kwargs)
		return super().get_context_data(*args, **kwargs)


class HomeRedirectView(RedirectView):
    pattern_name = 'home_user'
    permanent = False
    query_string = True

    def get_redirect_url(self, *args, **kwargs):
        print(kwargs)
        if kwargs.get('user') == 'aria':
            print('merubah data')
            kwargs['user'] = 'kamal'
        print(kwargs)
        return super().get_redirect_url(*args, **kwargs)