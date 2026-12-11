from django.shortcuts import render

from . models import Post

# Create your views here.
def index(request):
	posts = Post.objects.all();
	categories = Post.objects.values('category').distinct();
	context = {
		'Judul': "Home Blog",
		'Content': 'Ini adalah halaman konten blog',
		'Categories' : categories,
		'Posts' : posts,
	}

	return render(request, 'blog/index.html', context)

def categoryPost(request, categoryInput):
	posts = Post.objects.filter(category=categoryInput);

	categories = Post.objects.values('category').distinct();

	context = {
		'Judul': "Home Blog",
		'Content': 'Tampilkan berdasarkan kategori',
		'Categories' : categories,
		'Posts' : posts,
	}

	return render(request, 'blog/category.html', context)

def detailPost(request, slugInput):
	posts = Post.objects.get(slug=slugInput);
	categories = Post.objects.values('category').distinct();
	context = {
		'Judul': "Home Blog",
		'Content': 'Ini adalah halaman konten blog',
		'Categories' : categories,
		'Posts' : posts,
	}

	return render(request, 'blog/detail.html', context)
