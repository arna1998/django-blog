from .models import Post

def recent_posts(request):
    posts = Post.objects.order_by('-date')[:5]
    return {'recent_posts': posts}