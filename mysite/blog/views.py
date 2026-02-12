from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.template.context_processors import request

from .models import Post, Comments , Profile , Favorite
from .forms  import CommentForm , HomeForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import redirect
from django.views import View
from django.contrib.auth import login
from django.contrib.auth.models import User

# Create your views here.

def  first_page(request):
    posts=Post.objects.order_by('-date')[:3]
    return render(request, 'blog/index.html', {"posts":posts})

def  posts(request):
    posts = Post.objects.all().order_by("-date")
    return render(request,'blog/all_posts.html', { "posts": posts })

def posts_detail(request, slug):
    post_id = request.POST.get("post_id")
    user_id = request.POST.get("user_id")
    post_obj = get_object_or_404(Post, id=post_id)
    user_obj = get_object_or_404(User, id=user_id)

    is_fav = False
    post = get_object_or_404(Post, slug=slug)
    allcomment = Comments.objects.filter(post=post)
    if request.method=='POST':
        button = request.POST.get("button")
        if button == "form":
           form = CommentForm(request.POST)
           if form.is_valid():
               comment = form.save(commit=False)
               comment.post = post
               comment.save()
               return redirect('thankyou', slug=post.slug)
        else:
            post_id = request.POST.get("post_id")
            user_id = request.POST.get("user_id")
            post_obj = get_object_or_404(Post, id=post_id)
            user_obj = get_object_or_404(User, id=user_id)
            if button == "favorite":
                is_fav=True
                Favorite.objects.create(user=user_obj , post=post_obj)
            elif button == "unfavorite":
                is_fav=False
                Favorite.objects.filter(user=user_obj, post=post_obj).delete()
            form = CommentForm(request.POST)
            if form.is_valid():
                fav = form.save(commit=False)
                fav.save()


    else:
        form = CommentForm()

    return render(request,'blog/post_datail.html',
    {"post":post, "img":post.img_name, "post_tags": post.tags.all(), "form":form,
     "allcomment": allcomment , "is_fav": is_fav})

def thankyou(request, slug ):
    return render(request, 'blog/thankyou.html', {"slug":slug})

class sign_up(View):
    def get(self,request):
        form = UserCreationForm()
        return render(request, 'blog/sign_up.html', {"form":form})

    def post(self,request):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request, user)
            return redirect('firstpage')

        return render(request, 'blog/sign_up.html', {"form": form})

class log_in(View):
    def get(self,request):
        form = AuthenticationForm()
        return render(request, 'blog/sign_up.html', {"form":form})

    def post(self,request):
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()  # <--- THIS gives you the logged-in user
            login(request, user)
            return redirect('firstpage')

        return render(request, 'blog/log_in.html', {"form": form})


def stored_file(file):
    with open("media/profiles/image.jpg", "wb+") as dest:
        for chunk in file.chunks():
            dest.write(chunk)

class home(View):
    def get(self, request):
        profile=request.user.profile
        form=HomeForm(instance=profile)
        return render(request,'blog/home.html',{'form':form ,"profile":profile})

    def post(self,request):
        profile = request.user.profile
        form=HomeForm(request.POST, request.FILES ,instance=profile)
        if form.is_valid():
            form.save()
        return render(request,'blog/home.html',{"form":form ,"profile": profile})

def  All_fav(request):
    all_fav = Favorite.objects.all()
    return render(request,'blog/all_fav.html', { "all_fav": all_fav })


