from django.core.cache import cache
from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile, Post, Comment
from .forms import LoginForm, RegisterForm, PostForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import translation


def home(request):
    profile = None
    if request.user.is_authenticated:
        profile = Profile.objects.filter(user123=request.user).first()
    posts = Post.objects.all().order_by('-date')  # все посты, сортировка по дате (новые сверху)
    return render(request, 'home.html', {'posts': posts, 'profile': profile})

def login_register(request):
    # Если пользователь уже вошёл — сразу ведём в профиль
    if request.user.is_authenticated:
        return redirect("profile", profile_id=request.user.id)

    login_form = LoginForm()
    register_form = RegisterForm()

    # ---------- АВТОРИЗАЦИЯ ----------
    if request.method == "POST" and "login_btn" in request.POST:
        login_form = LoginForm(request.POST)

        if login_form.is_valid():
            login_value = login_form.cleaned_data["login"]
            password = login_form.cleaned_data["password"]

            # Получаем Django User по логину
            try:
                profile = Profile.objects.get(login=login_value)
                user = profile.user123  # связанный User
            except Profile.DoesNotExist:
                messages.error(request, "Неверный логин или пароль.")
                return redirect("login")

            # Правильная проверка пароля!
            # user = authenticate(request, username=user.username, password=password)

            # ❗ Проверка логина/пароля в твоей модели Profile
            if profile.password != password:
                messages.error(request, "Неверный логин или пароль.")
                return redirect("login")

            if user is not None:
                cache.clear()
                login(request, user)  # вот теперь CSRF работает корректно
                return redirect("profile", profile_id=profile.id)
            else:
                messages.error(request, "Неверный логин или пароль.")

    # ---------- РЕГИСТРАЦИЯ ----------
    if request.method == "POST" and "register_btn" in request.POST:
        register_form = RegisterForm(request.POST, request.FILES)

        if register_form.is_valid():
            login_value = register_form.cleaned_data["login"]
            password = register_form.cleaned_data["password"]
            mail = register_form.cleaned_data["mail"]

            # Создаём аккаунт Django User
            user = User.objects.create_user(username=login_value, password=password, email=mail)
            # Создаём профиль
            profile = register_form.save(commit=False)
            profile.user123 = user
            profile.save()
            cache.clear()
            login(request, user)
            #return redirect("login")
            return redirect("profile", profile_id=profile.id)
            # user.id
        else:
            print(register_form.errors)
            messages.error(request, "Исправьте ошибки в форме регистрации.")

    return render(request, "login.html", {
        "login_form": login_form,
        "register_form": register_form,
    })

def logout_view(request):
    cache.clear()
    logout(request)
    return redirect("login")

def profile(request, profile_id):
    # Получаем профиль по ID
    profile = get_object_or_404(Profile, id=profile_id)
    return render(request, 'profile.html', {'profile': profile})


def post(request, post_id):
    # Получение пост по ID
    post = get_object_or_404(Post, id=post_id)
    comments = Comment.objects.filter(post=post)
    return render(request, 'post.html', {'post': post, 'comments': comments})

def create_post(request):
    if not request.user.is_authenticated:
        return redirect("login")

    try:
        profile = Profile.objects.get(user123=request.user)
    except Profile.DoesNotExist:
        messages.error(request, "Ваш профиль не найден.")
        return redirect("login")

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = profile  # автор из Profile
            post.save()
            return redirect('post', post_id=post.id)
            #return redirect('/')  # или на страницу с постами
    else:
        form = PostForm()

    return render(request, 'create_post.html', {'form': form, 'profile': profile})

def add_comment(request, post_id):
    if not request.user.is_authenticated:
        return redirect("login")

    try:
        profile = Profile.objects.get(user123=request.user)
    except Profile.DoesNotExist:
        messages.error(request, "Ваш профиль не найден.")
        return redirect("login")

    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        text = request.POST.get('text')
        parent_id = request.POST.get('parent_comment')
        parent = Comment.objects.get(id=parent_id) if parent_id else None

        Comment.objects.create(
            text=text,
            author=profile,  # автор из Profile
            post=post,
            parent_comment=parent
        )

        cache.clear()

    return redirect('post', post_id=post_id)

def toggle_favorite(request, post_id):
    if not request.user.is_authenticated:
        return redirect("login")

    post = get_object_or_404(Post, id=post_id)

    if request.user in post.favorites.all():
        post.favorites.remove(request.user)
    else:
        post.favorites.add(request.user)

    return redirect('post', post_id=post_id)

def favorites_list(request):
    if not request.user.is_authenticated:
        return redirect("login")

    posts = request.user.favorite_posts.all()
    return render(request, 'favorites.html', {'posts': posts})

def switch_language(request, lang):
    response = redirect(request.META.get('HTTP_REFERER', '/'))
    translation.activate(lang)
    response.set_cookie('django_language', lang)
    #request.session['django_language'] = lang
    return response
