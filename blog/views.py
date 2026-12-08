from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from django.utils import timezone
from .forms import PostForm

# Create your views here.
# make sure to wite a function that matches the name in the urls.py file


# all functions take in a request
def post_list(request):
    # we can create a query that will allow us to store the list of objects in a posts varaible
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    # three arguments when rendering - request, html page that needs to be loaded, data that is needed to be passed to the html page
    # in between teh {} we create a binding... we bind the post variable to a variable name that the html page will use to load the results of the query
    # 'name_of_html_variable' : query_result_variable
    return render(request, 'blog/post_list.html', {'posts' : posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})