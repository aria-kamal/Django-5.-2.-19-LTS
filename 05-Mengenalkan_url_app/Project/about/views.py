from django.shortcuts import render

# Create your views here.
def index(request):
	return render(request, 'about.html')

def history(request):
	return HTTPResponse("ini history dari About")