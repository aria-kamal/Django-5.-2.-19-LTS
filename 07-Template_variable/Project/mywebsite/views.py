from django.shortcuts import render

def index(request):
	context = {
		'judul':'Boengkam Company',
		'owner' : 'Aria Kamal',
	}

	return render(request,'index.html', context)