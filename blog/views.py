from django.shortcuts import render, get_object_or_404
from .models import Post, Category

def post_list(request):
    posts = Post.objects.filter(is_published=True)
    categories = Category.objects.all()
    cat = request.GET.get('category')
    if cat:
        posts = posts.filter(category__slug=cat)
    return render(request, 'blog/list.html', {'posts': posts, 'categories': categories, 'active_cat': cat})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    related = Post.objects.filter(is_published=True).exclude(pk=post.pk)[:3]
    return render(request, 'blog/detail.html', {'post': post, 'related': related})
