from django.urls import path
from . import views

app_name = "my_blog"
urlpatterns = [
    # Home page
    path("", views.get_blog_posts, name="index"),
    # Page for showing posts
    path("posts/", views.get_blog_posts, name="posts"),
    # Show a single post page
    path("posts/<int:post_id>/", views.get_post, name="post"),
    # Create Post
    path("create_post/", views.post_create, name="post_create"),
    # Update existing post
    path("update_post/<int:post_id>", views.post_update, name="post_update"),
    # Make a comment
    path("posts/<int:post_id>/comment", views.create_comment, name="create_comment"),
]
