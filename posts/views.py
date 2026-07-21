from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse_lazy
from .models import Post, Like, Comment
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.views.generic.edit import FormView
from django.contrib.auth import login
from django.core.paginator import Paginator

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    liked_post_ids = set()
    if request.user.is_authenticated:
        liked_post_ids = set(
            Like.objects.filter(user=request.user, post__in=page_obj.object_list).values_list('post_id', flat=True)
        )

    return render(request, 'post/post_list.html', {
        'page_obj': page_obj,
        'liked_post_ids': liked_post_ids,
    })

def create_post(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')
        user = request.user
        if image:
            Post.objects.create(title=title, content=content, image=image, user=user)
        else:
            Post.objects.create(title=title, content=content, user=user)
        return redirect('post_list')
    return render(request, 'post/create_post.html')
    
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post_is_liked = False

    if request.user.is_authenticated:
        post_is_liked = Like.objects.filter(post=post, user=request.user).exists()

    return render(request, 'post/post_detail.html', {
        'post': post,
        'post_is_liked': post_is_liked,
    })

def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)
    post.delete()
    return redirect('post_list')

def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        image = request.FILES.get('image')
        if image:
            post.image = image
        post.save()
        return redirect('post_list')
    return render(request, 'post/edit_post.html', {'post': post})

def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        content = request.POST.get('content')
        user = request.user if request.user.is_authenticated else None
        post.comments.create(content=content, user=user)
    return redirect('post_detail', post_id=post_id)

def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user.is_authenticated:
     likes = Like.objects.filter(post=post, user=request.user)
     if likes.exists():
        likes.delete()
     else:
        Like.objects.create(post=post, user=request.user)
    return redirect('post_list')

def dashboard(request):
    user = request.user

    total_posts = Post.objects.filter(user=user).count()
    total_comments = Comment.objects.filter(post__user=user).count()
    total_likes = Like.objects.filter(post__user=user).count()

    latest_posts = Post.objects.filter(user=user).order_by('-created_at')[:5]
    latest_comments = Comment.objects.filter(post__user=user).order_by('-created_at')[:5]

    context = {
        'total_posts': total_posts,
        'total_comments': total_comments,
        'total_likes': total_likes,
        'latest_posts': latest_posts,
        'latest_comments': latest_comments,
    }

    return render(request, 'post/dashboard.html', context)