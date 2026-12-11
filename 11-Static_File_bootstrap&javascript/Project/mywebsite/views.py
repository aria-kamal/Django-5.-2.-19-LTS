from django.shortcuts import render

def index(request):
	context = {
		'title':'Boengkam Company',
		'heading': 'Selamat Datang',
		'subheading':'di Virtual Office',
	}
	return render(request, 'index.html', context)	