from django.shortcuts import render, get_object_or_404
from django.utils import timezone

from blog.models import Post, Category

POSTS_ON_MAIN_PAGE = 5


def get_posts(queryset=None):
    if queryset is None:
        queryset = Post.objects
    return queryset.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )


def index(request):
    context = {
        'post_list': get_posts()[:POSTS_ON_MAIN_PAGE]
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    context = {
        'post': get_object_or_404(
            get_posts(),
            id=post_id,
        )
    }
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True)

    posts = get_posts(category.posts)
    context = {
        'category': category,
        'post_list': posts
    }
    return render(request, 'blog/category.html', context)
