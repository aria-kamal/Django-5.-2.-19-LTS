from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse

# Create your views here.
from . forms import PostForm
from . models import PostModel

def index(request):
    posts = PostModel.objects.all()

    context = {
        'page_title': 'List post',
        'posts': posts,
    }
    return render(request, 'blog/index.html', context)

def create(request):
    post_form = PostForm()
    if request.method == 'POST':
        PostModel.objects.create(
            judul = request.POST.get('judul'),
            body = request.POST.get('body'),
            category = request.POST.get('category'),
        )
        return HttpResponseRedirect(reverse('blog:index'))

    post_form = PostForm()
    context = {
        'page_title': 'Create Post',
        'post_form': post_form,
    }
    return render(request, 'blog/create.html', context)