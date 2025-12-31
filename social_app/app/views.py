from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.shortcuts import get_object_or_404, redirect
from .models import Post,Profile,Comment,Story,Like
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from django.db.models import Count

@login_required
def home(request):
    stories = Story.objects.filter(
        created_at__gte = timezone.now() - timedelta(hours=24)
    ).order_by('-created_at')
    #posts = Post.objects.all().order_by('-created_at')
    posts = Post.objects.annotate(likes_count=Count('likes'))
    return render(request, "home.html", {'posts': posts,'stories':stories})

@login_required
def follow_user(request, user_id):
    user_to_follow = get_object_or_404(User, id=user_id)
    profile = Profile.objects.get(user=user_to_follow)

    if request.user in profile.followers.all():
        profile.followers.remove(request.user)
    else:
        profile.followers.add(request.user)

    return redirect('profile', user_id=user_id)

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post,id=post_id)
    like = Like.objects.filter(user=request.user,post=post).first()
   
    if like:
        like.delete()
        print("exists:",like)

    else:
        Like.objects.create(user=request.user,post=post)
        print("like created")

    likes_count = Like.objects.filter(post=post).count()  
    print("count:",likes_count)  
    return JsonResponse({'likes_count':likes_count})     


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        comment = Comment.objects.create(
            post=post,
            user=request.user,
            text=request.POST.get('text')
        )
    return JsonResponse({
        'username':comment.user.username,
        'text':comment.text
    })

def register_view(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        confirm=request.POST['confirm']

        if password != confirm:
            return HttpResponse("Miss match password,TRY AGAIN")
        else:
            user=User.objects.create_user(username=username,password=password)
            return redirect('login')    
    else:
        return render(request,'register.html')    
    

def login_view(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            return HttpResponse("login failed")    
    else:
        return render(request,'login.html')    

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def create_post(request):
    if request.method == "POST":
        Post.objects.create(
            user = request.user,
            content = request.user,
            media = request.FILES.get('media')
        )
        return redirect('home')
    return render(request,'create_post.html')   

def delete_expired_stories():
    Story.objects.filter(created_at__lt = timezone.now() - timedelta(hours=24)).delete()     

@login_required
def add_story(request):
    if request.method == 'POST':
        Story.objects.create(
            user=request.user,
            media=request.FILES['media']
        )
        return redirect('home')
    return render(request,'add_story.html')    

@login_required
def create_post(request):
    if request.method == 'POST':
        post = Post.objects.create(
            user = request.user,
            content = request.POST.get('content'),
            media = request.FILES.get('media')
        )
        return redirect('home')
    return render(request,'create_post.html')

@login_required
def view_story(request, story_id):
    story = get_object_or_404(Story, id=story_id)
    return render(request, 'view_story.html', {'story': story})