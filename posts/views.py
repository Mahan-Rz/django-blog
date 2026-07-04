from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse_lazy
from .models import Like, Post, Like, Comment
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
    return render(request, 'post/post_list.html', {'page_obj': page_obj})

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
    return render(request, 'post/post_detail.html', {'post': post})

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

class TailwindAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
            })

class TailwindUserCreationForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
        })

class Login(LoginView):
    template_name = 'post/login.html'
    form_class = TailwindAuthenticationForm
    redirect_authenticated_user = True

class Logout(LogoutView):
    next_page = reverse_lazy('login')

class Signup(FormView):
    template_name = 'post/signup.html'
    form_class = TailwindUserCreationForm
    redirect_authenticated_user = True
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
     user = form.save()
     if user is not None:
        login(self.request, user)
     return super(Signup, self).form_valid(form)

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