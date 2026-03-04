from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Post, Category, Ad
import random


def get_random_ads(count=4):
    ads = list(Ad.objects.all())
    return random.sample(ads, min(count, len(ads)))


def index(request):
    latest_posts = Post.objects.select_related('category').order_by('-created_at')[:4]
    all_posts = list(Post.objects.select_related('category').all())
    random_posts = random.sample(all_posts, min(6, len(all_posts)))
    ads = get_random_ads(4)
    return render(request, 'news/index.html', {
        'latest_posts': latest_posts,
        'random_posts': random_posts,
        'ads': ads,
    })


def all_news(request):
    posts = Post.objects.select_related('category').order_by('-created_at')
    ads = get_random_ads(4)
    return render(request, 'news/all_news.html', {
        'posts': posts,
        'ads': ads,
    })


def read_news(request, post_id):
    post = get_object_or_404(Post.objects.select_related('category'), id=post_id)
    related_posts = list(Post.objects.select_related('category').filter(
        category=post.category
    ).exclude(id=post_id))
    related_posts = random.sample(related_posts, min(4, len(related_posts)))
    return render(request, 'news/read_news.html', {
        'post': post,
        'related_posts': related_posts,
    })


def news_by_category(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.select_related('category').filter(category=category).order_by('-created_at')
    return render(request, 'news/news_by_category.html', {
        'category': category,
        'posts': posts,
    })


def search(request):
    return render(request, 'news/search.html')


def search_results(request):
    query = request.GET.get('q', '').strip()
    posts = []
    if query:
        posts = Post.objects.select_related('category').filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(excerpt__icontains=query)
        ).order_by('-created_at')
    return render(request, 'news/search_results.html', {
        'posts': posts,
        'query': query,
    })
