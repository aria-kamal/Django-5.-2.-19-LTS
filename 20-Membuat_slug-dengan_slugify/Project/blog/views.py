from django.http import HttpResponse
from .models import Post

def index(request):
    return HttpResponse("Home Blog")

def categoryPost(request, categoryInput):
    posts = Post.objects.filter(category=categoryInput)
    print(posts)
    return HttpResponse(f"<h1>Kategori: {categoryInput}</h1>")

def singlePost(request, slugInput):
    postSlug = Post.objects.get(slug=slugInput)

    judul = f"<h1>{postSlug.judul}</h1>"
    body = f"<p>{postSlug.body}</p>"
    category = f"<p>{postSlug.category}</p>"

    return HttpResponse(judul + body + category)