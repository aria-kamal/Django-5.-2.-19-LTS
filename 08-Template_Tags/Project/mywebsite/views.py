from django.shortcuts import render

def index(request):
	context = {
		'judul': 'Boengkam Company',
		'subjudul': 'Selamat datang',
		'nav': [
			['/','Home'],
			['/blog', 'Blog'],
			['/about', 'About'],
			['/contact', 'Contact'],
		]
	}
	return render(request,'index.html', context)