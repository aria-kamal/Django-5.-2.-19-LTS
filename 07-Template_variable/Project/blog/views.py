from django.shortcuts import render

# Create your views here.

def index(request):
	context = {
		'judul' : 'Blog boengkam',
		'owner' : 'siapa aja deh',
	}
	return render(request, 'blog/index.html', context)

def news(request):
	context = {
		'judul' : 'News',
		'owner' : 'Gak tau',
	}
	return render(request, 'blog/index.html', context)

def cerita(request):
	context = {
		'judul' : 'Cerita',
		'owner' : 'Mafi Ism',
	}
	return render(request, 'blog/index.html', context)