from django.shortcuts import render
from.models import Post
def Post_list(request):
    posts=Post.published.all()
    return render(
        request,
        'blog/post/list.html',
        {'posts':posts}
    )
def post_detail(repuest,id):
    post=get_object_or_404(
        id=id,
        status=Post.Status.PUBLISHED
             
    )
    
