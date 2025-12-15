from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import BlogPostForm, SignUpForm
from .models import BlogPost


@require_http_methods(['GET', 'POST'])
def home(request):
    form = BlogPostForm()
    search_query = request.GET.get('search', '')
    posts = BlogPost.objects.select_related('author')

    # Apply search filter if query exists
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | Q(content__icontains=search_query)
        )

    # Pagination: 3 posts per page
    paginator = Paginator(posts, 3)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'Log in to publish a blog post.')
            return redirect('login')
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Blog post published.')
            return redirect('home')

    return render(
        request,
        'posts/home.html',
        {
            'posts': page_obj,
            'form': form,
            'search_query': search_query,
        },
    )


@require_http_methods(['GET', 'POST'])
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        messages.success(request, 'Welcome back!')
        return redirect('home')

    return render(request, 'accounts/login.html', {'form': form})


@require_http_methods(['POST'])
@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


@require_http_methods(['GET', 'POST'])
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = SignUpForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Account created. Share your first post!')
        return redirect('home')

    return render(request, 'accounts/register.html', {'form': form})


@require_http_methods(['GET', 'POST'])
@login_required
def update_post(request, post_id):
    """Update an existing blog post. Only the author can update their own posts."""
    post = get_object_or_404(BlogPost, id=post_id)
    
    # Check if the user is the author of the post
    if post.author != request.user:
        messages.error(request, 'You do not have permission to edit this post.')
        return redirect('home')
    
    form = BlogPostForm(instance=post)
    
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('home')
    
    return render(request, 'posts/update_post.html', {'form': form, 'post': post})


@require_http_methods(['POST'])
@login_required
def delete_post(request, post_id):
    """Delete a blog post. Only the author can delete their own posts."""
    post = get_object_or_404(BlogPost, id=post_id)
    
    # Check if the user is the author of the post
    if post.author != request.user:
        messages.error(request, 'You do not have permission to delete this post.')
        return redirect('home')
    
    post.delete()
    messages.success(request, 'Post deleted successfully!')
    return redirect('home')
