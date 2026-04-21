from django.shortcuts import redirect, render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.shortcuts import get_object_or_404
from posts.forms import PostForm, CommentForm
from posts.models import Post, Comment, Profile
from django.contrib.auth.models import User

# Create your views here.
def feed_view(request):
    posts = Post.objects.select_related('author')\
            .prefetch_related(
                'likes',
                'comments',
                'comments__author',
                'comments__likes',
                'comments__replies',
                'comments__replies__author',
            )\
                .all().order_by('-created_at')

    form = PostForm()
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.author = request.user
            new_post.save()
            form.save_m2m()  
            return redirect('feed')
    
    context = {
        'posts': posts,
        'form': form,
    }
    return render(request, 'feed.html', context)

def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
        
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))


def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            new_comment = form.save(commit=False)
            new_comment.post = post        
            new_comment.author = request.user 
            new_comment.save()
            
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))

def reply_to_comment(request, comment_id):
    parent_comment = get_object_or_404(Comment, id=comment_id)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            reply_comment = form.save(commit=False)
            reply_comment.post = parent_comment.post  
            reply_comment.author = request.user
            reply_comment.save()
            
            parent_comment.replies.add(reply_comment)
            
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))



def like_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    
    if request.user in comment.likes.all():
        comment.likes.remove(request.user)
    else:
        comment.likes.add(request.user)
        
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))

def profile_view(request, username):
    user_profile = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user_profile).select_related('author')\
            .prefetch_related(
                'likes',
                'comments',
                'comments__author',
                'comments__likes',
                'comments__replies',
                'comments__replies__author',
            )\
                .all().order_by('-created_at')
    form = PostForm()
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.author = request.user
            new_post.save()
            form.save_m2m()  
            return redirect('profile', username=username)
    context = {
        'user_profile': user_profile,
        'posts': posts,
        'form': form,
    }
    return render(request, 'profile.html', context)


def follow_unfollow(request, username):
    target_user = get_object_or_404(User, username=username)

    target_profile, _ = Profile.objects.get_or_create(user=target_user)
    current_profile, _ = Profile.objects.get_or_create(user=request.user)

    if target_profile == current_profile:
        return redirect('profile', username=username)

    if target_profile in current_profile.following.all():
        current_profile.following.remove(target_profile)
    else:
        current_profile.following.add(target_profile)

    return redirect('profile', username=username)