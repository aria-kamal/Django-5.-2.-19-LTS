from django.shortcuts import render

# Create your views here.
def index(request):
	context = {
		'title':"Blog",
		'heading':'Blog boengkam',
		'subheading': 'Jurnal Boengkam',
	}

	return render(request,'blog/index.html', context)