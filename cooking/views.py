from django.shortcuts import render, redirect
from .models import Post, Category, Comment
from django.db.models import F, Q
from django.shortcuts import get_object_or_404
from .forms import PostAddForm, LoginForm, RegistrationForm, CommentForm
from django.contrib.auth import login, logout
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from django.contrib.auth.views import PasswordChangeView
from .serializers import PostSerializer, CategorySerializer
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated

# def index_view(request):
#     posts = Post.objects.order_by('-pk')
#     sum_of_posts = posts.count()
#     context={
#         'sum_of_posts': sum_of_posts,
#         'title': 'Главная страница',
#         'posts': posts,
#     }
#     return render(request, 'cooking/index.html', context)


class TitleMixin:
    """Миксин для добавления title в контекст"""
    title = None
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.title:
            context['title'] = self.title
        return context


class Index(TitleMixin, ListView):
    model = Post
    context_object_name = 'posts'
    template_name = 'cooking/index.html'
    title = 'Главная страница'


# def category_list(request, pk):
#     posts = Post.objects.filter(category_id=pk).order_by('-pk')
#     context={
#         'title': posts[0].category if posts.exists() else None,
#         'posts': posts,
#     }
#     return render(request, 'cooking/index.html', context)


class ArticleByCategory(Index):


    def get_queryset(self):

        return Post.objects.filter(category_id=self.kwargs['pk'], is_published=True).order_by('-pk')


    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data()
        category = Category.objects.get(pk=self.kwargs['pk']) 
        context['title'] = category.title 
        return context
    
    
# def post_detail(request, pk):
    # Post.objects.filter(pk=pk).update(watched=F('watched') + 1 )

#     article = get_object_or_404(Post, pk=pk)

#     ext_post = Post.objects.all().order_by('-watched')
#     ext_post = ext_post.exclude(id=pk)[:3]
    
#     context={
#         'title': article.title,
#         'post': article,
#         'ext_posts': ext_post,
#     }
#     return render(request, 'cooking/article_detail.html', context)


class PostDetail(TitleMixin, DetailView):

    model = Post
    template_name='cooking/article_detail.html'


    def get_context_data(self, **kwargs):
        context = super().get_context_data()

        Post.objects.filter(pk=self.kwargs['pk']).update(watched=F('watched') + 1 )
        post = self.get_object()
        posts = Post.objects.all().exclude(pk=self.kwargs['pk']).order_by('-watched')[:4]
        context['title'] = post.title
        context['ext_posts'] = posts
        context['comments']  = Comment.objects.filter(post=post)
        if self.request.user.is_authenticated:
            context['comment_form'] = CommentForm
        return context


# def add_post(request):
#     if request.method == 'POST':
#         form = PostAddForm(request.POST, request.FILES)
#         if form.is_valid():
#             post = form.save()
#             return redirect('post_detail', post.pk)
#     else:
#         form = PostAddForm()
    
#     context = {
#         'form': form,
#         'title': 'Добавить статью',
#     }

#     return render(request, 'cooking/article_add_form.html', context)


class AddPost(CreateView):

    form_class = PostAddForm
    template_name = 'cooking/article_add_form.html'
    extra_context = {'title': 'Добавить статью'}

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    

class PostUpdate(UpdateView):

    model = Post
    form_class = PostAddForm
    template_name = 'cooking/article_add_form.html'
    extra_context = {'title': 'Изменить статью'}


class PostDelete(DeleteView):
    """Удаление статей"""
    model = Post
    success_url = reverse_lazy('index')
    context_object_name = 'post'
    extra_context = {'title': 'Подтверждение'}


class SearchResult(Index):
    """Поиск статей"""

    def get_queryset(self):

        word = self.request.GET.get('q')
        posts = Post.objects.filter(
            Q(title__icontains=word) | Q(content__icontains=word)
        )
        return posts

def add_comment(request, post_id):
    form = CommentForm(data=request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.user = request.user
        comment.post = Post.objects.get(pk=post_id)
        comment.save()
        messages.success(request, 'Ваш комментарий успешно добавлен')

    return redirect('post_detail', post_id)


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Вы успешно вошли в аккаунт')
            return redirect('index')
    else:
        form = LoginForm()

    context = {
        'title': 'Авторизация пользователя',
        'form': form,
    }

    return render(request, 'cooking/login_form.html', context)


def user_logout(request):
    logout(request)

    return redirect('index')


def user_registration(request):
    if request.method == 'POST':
        form = RegistrationForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('login')

    else:
        form = RegistrationForm()

    context = {
        'title': 'Регистрация пользователя',
        'form': form,
    }

    return render(request, 'cooking/reg_form.html', context)

def profile(request, user_id):
    user = User.objects.get(pk=user_id)
    posts = Post.objects.filter(author=user)

    context = {
        'user': user,
        'posts': posts
    }

    return render(request, 'cooking/profile.html', context)


class UserPasswordChange(PasswordChangeView):
    success_url = reverse_lazy('index')
    template_name = 'cooking/password_change_form.html'


class CookingAPI(ListAPIView):
    queryset = Post.objects.filter(is_published=True)
    serializer_class = PostSerializer

class CookingAPIDetail(RetrieveAPIView):
    queryset = Post.objects.filter(is_published=True)
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticated,)


class CookingAPICategory(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CookingAPICategoryDetail(RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer