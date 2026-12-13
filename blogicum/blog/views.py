from django.utils import timezone
from django.shortcuts import render, get_object_or_404
from blog.models import Post, Category

POSTS_ON_MAIN_PAGE = 5


def get_posts():
    return Post.objects.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )


def index(request):
    posts = get_posts().order_by('-pub_date')[:POSTS_ON_MAIN_PAGE]
    context = {
        'post_list': posts
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, id):
    post = get_object_or_404(
        get_posts(),
        id=id,
    )
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True)

    posts = get_posts().filter(
        category=category,
    )
    context = {
        'category': category,
        'post_list': posts
    }
    return render(request, 'blog/category.html', context)
