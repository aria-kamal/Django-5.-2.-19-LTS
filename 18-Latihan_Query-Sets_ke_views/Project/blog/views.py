from django.shortcuts import render

from .models import Post

# Create your views here.
def index(request):
	posts = Post.objects.all();
	print(posts)
	context = {
		'title':'Blog',
		'heading' : 'Selamat Datang di Blog',
		'category' : 'All',
		'Posts' : posts,
	}

	return render(request, 'index.html', context)

def blog(request):
	posts = Post.objects.filter(category='blog');
	print(posts)
	context = {
		'title':'Blog',
		'heading' : 'Selamat Datang di Blog',
		'category' : 'blog',
		'Posts' : posts,
	}

	return render(request, 'index.html', context)\

def jurnal(request):
	posts = Post.objects.filter(category='jurnal');
	print(posts)
	context = {
		'title':'Blog',
		'heading' : 'Selamat Datang di Blog',
		'category' : 'jurnal',
		'Posts' : posts,
	}

	return render(request, 'index.html', context)

def berita(request):
	posts = Post.objects.filter(category='berita');
	print(posts)
	context = {
		'title':'Blog',
		'heading' : 'Selamat Datang di Blog',
		'category' : 'berita',
		'Posts' : posts,
	}

	return render(request, 'index.html', context)

def unik(request):
	posts = Post.objects.filter(category='unik');
	print(posts)
	context = {
		'title':'Blog',
		'heading' : 'Selamat Datang di Blog',
		'category' : 'unik',
		'Posts' : posts,
	}

	return render(request, 'index.html', context)

def gosip(request):
	posts = Post.objects.filter(category='gosip');
	print(posts)
	context = {
		'title':'Blog',
		'heading' : 'Selamat Datang di Blog',
		'category' : 'gosip',
		'Posts' : posts,
	}

	return render(request, 'index.html', context)