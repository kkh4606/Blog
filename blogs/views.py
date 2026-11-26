from django.shortcuts import render, redirect
from .models import Blog
from .forms import PostForm
from django.contrib.auth.decorators import login_required
from django.http import Http404


# Create your views here.


def index(request):
    """Home page"""
    return render(request, "index.html")


@login_required
def get_blog_posts(request):
    """Get all blog posts"""

    posts = Blog.objects.order_by("-date_added")

    context = {"posts": posts}
    return render(request, "posts.html", context)


@login_required
def get_post(request, post_id):
    """Get a single post"""
    post = Blog.objects.get(id=post_id)
    context = {"post": post}
    return render(request, "post.html", context)


@login_required
def post_create(request):
    """Function for creating post"""

    if request.method != "POST":
        form = PostForm()

    else:
        form = PostForm(data=request.POST)

        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.owner = request.user
            new_post.save()
            return redirect("my_blog:posts")

    context = {"form": form}

    return render(request, "post_create.html", context)


@login_required
def post_update(request, post_id):
    """Update an existing post."""
    post = Blog.objects.get(id=post_id)

    check_post_owner(post, request.user)

    if request.method != "POST":
        # No data submitted; create a blank form.
        form = PostForm(instance=post)

    else:
        form = PostForm(instance=post, data=request.POST)

        if form.is_valid():
            form.save()
            return redirect("my_blog:post", post_id=post.id)

    context = {"post": post, "form": form}

    return render(request, "post_update.html", context)


def check_post_owner(post, user):
    """Check the login user own the post.
    if not return 404 error.
    """
    if post.owner != user:
        raise Http404
