from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.urls import reverse

from .models import Category, ContentGames, Comment, Profile
from .forms import LoginForm, RegisterUserForm, CommentForm, UserDataChangeForm, ProfileChangeForm, \
    UserChangePasswordForm
from django.views.generic import UpdateView


# Create your views here.
def main_page(request):
    contents = ContentGames.objects.all().order_by('-created_at')

    context = {
        'name': 'gameSelect',
        'contents': contents
    }

    return render(request, 'gameSelect/index.html', context)


def content_by_category(request, pk):
    contents = ContentGames.objects.filter(category=pk)
    cat = Category.objects.get(pk=pk)

    context = {
        'contents': contents,
        'name': f'gameSelect {cat.name}'
    }

    return render(request, 'gameSelect/index.html', context)


def content_detail(request, pk):
    content = ContentGames.objects.get(pk=pk)
    same_contents = ContentGames.objects.filter(category__in=content.category.all()).distinct().exclude(pk=content.pk)

    context = {
        'content': content,
        'name': content.name,
        'same_contents': same_contents.order_by('-created_at'),
        'comments': Comment.objects.filter(content=content).order_by('-created_at')
    }
    if request.user.is_authenticated:
        context['comment_form'] = CommentForm()
    return render(request, 'gameSelect/content_detail.html', context)


def login_user_view(request):
    if request.user.is_authenticated:
        return redirect('main')
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user:
                login(request, user)
                return redirect('main')
    else:
        form = LoginForm()

    context = {
        'name': 'Авторизация',
        'form': form
    }

    return render(request, 'gameSelect/login.html', context)


def logout_user_view(request):
    logout(request)
    return redirect('main')


def register_user_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = RegisterUserForm(data=request.POST)
            if form.is_valid():
                user = form.save()
                profile = Profile.objects.create(user=user)
                profile.save()
                return redirect('login')

        else:
            form = RegisterUserForm()

        context = {
            'name': 'Регистрация',
            'form': form
        }

        return render(request, 'gameSelect/register.html', context)

    else:
        return redirect('main')


def comment_save(request, pk):
    if request.method == 'POST' and request.user.is_authenticated:
        if ContentGames.objects.filter(pk=pk).exists():
            form = CommentForm(data=request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.author = request.user
                comment.content = ContentGames.objects.get(pk=pk)
                comment.save()
                return redirect('content', pk)

        return redirect('main')

    else:
        return redirect('login')


class CommentUpdateView(LoginRequiredMixin, UpdateView):
    form_class = CommentForm
    model = Comment
    login_url = 'login'

    def get(self, request, *args, **kwargs):
        try:
            comment = Comment.objects.filter(pk=self.kwargs['pk']).first()
            return super(CommentUpdateView, self).get(request, *args, **kwargs)
        except:
            return redirect('main')

    def get_success_url(self):
        comment = Comment.objects.get(pk=self.kwargs['pk'])
        return reverse('content', kwargs={'pk': comment.content.pk})

    def form_valid(self, form):
        comment = Comment.objects.get(pk=self.kwargs['pk'])
        if comment.author == self.request.user:
            return super(CommentUpdateView, self).form_valid(form)

        return redirect('main')


def comment_delete_view(request, pk):
    if request.user.is_authenticated:
        if Comment.objects.filter(pk=pk).exists():
            comment = Comment.objects.get(pk=pk)
            comment.delete()
            return redirect('content', comment.content.pk)

        else:
            return redirect('main')
    else:
        return redirect('login')


def profile_user_view(request, pk):
    if request.user.is_authenticated:
        if User.objects.filter(pk=pk).exists():
            user = User.objects.get(pk=pk)
            profile = Profile.objects.get(user=user)
            context = {
                'name': f'Профиль {user.username}',
                'profile': profile,
                'user_form': UserDataChangeForm(instance=request.user),
                'profile_form': ProfileChangeForm(instance=request.user.profile),
                'form': UserChangePasswordForm(user)
            }
            return render(request, 'gameSelect/profile.html', context)
        else:
            return redirect('main')
    else:
        return redirect('login')


def change_user_profile_view(request):
    if request.user.is_authenticated and request.method == 'POST':
        user_form = UserDataChangeForm(request.POST, instance=request.user)
        profile_form = ProfileChangeForm(request.POST, request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()

        return redirect('profile', request.user.pk)
    else:
        return redirect('login')


def change_password_view(request, pk):
    if request.user.is_authenticated and request.method == 'POST':
        if User.objects.filter(pk=pk).exists():
            user = User.objects.get(pk=pk)
            form = UserChangePasswordForm(data=request.POST, user=user)
            if form.is_valid():
                user = form.save()
                update_session_auth_hash(request, user)
            return redirect('profile', request.user.pk)
        else:
            return redirect('main')
    else:
        return redirect('login')
