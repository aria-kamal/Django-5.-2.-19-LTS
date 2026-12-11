from django.shortcuts import render

# Create your views here.
def index(request):
	context = {
		'judul' : 'Blog',
		'subjudul' : 'Ini blog dari Boengkam Office',
		'banner' : 'blog/img/banner_blog.png',
		'app_css':'blog/css/styles.css',
	}
	return render(request,'index.html',context)