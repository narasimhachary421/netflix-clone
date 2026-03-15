from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Movie, UserProfile
from .forms import RegistrationForm, LoginForm


GENRE_MAP = {
    'action': 'Action',
    'comedy': 'Comedy',
    'drama': 'Drama',
    'horror': 'Horror',
    'sci-fi': 'Sci-Fi',
    'thriller': 'Thriller',
    'romance': 'Romance',
    'documentary': 'Documentary',
}

def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    movies = Movie.objects.all()
    featured = Movie.objects.filter(is_featured=True).first()
    # Group movies by genre
    movies_by_genre = {}
    for key in GENRE_MAP:
        qs = movies.filter(genre=key)[:8]
        if qs.exists():
            movies_by_genre[key] = list(qs)
    context = {
        'movies': movies,
        'featured': featured,
        'genre_map': GENRE_MAP,
        'movies_by_genre': movies_by_genre,
    }
    return render(request, 'streaming/home.html', context)


def movie_detail(request, movie_id):
    if not request.user.is_authenticated:
        return redirect('login')
    movie = get_object_or_404(Movie, id=movie_id)
    related = Movie.objects.filter(genre=movie.genre).exclude(id=movie_id)[:4]
    is_favorite = False
    if hasattr(request.user, 'userprofile'):
        is_favorite = request.user.userprofile.favorite_movies.filter(id=movie_id).exists()
    return render(request, 'streaming/movie_detail.html', {
        'movie': movie,
        'related': related,
        'is_favorite': is_favorite
    })


def movie_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    genre = request.GET.get('genre', '')
    movies = Movie.objects.filter(genre=genre) if genre else Movie.objects.all()
    return render(request, 'streaming/movie_list.html', {'movies': movies, 'genre': genre})


def toggle_favorite(request, movie_id):
    if not request.user.is_authenticated:
        return redirect('login')
    movie = get_object_or_404(Movie, id=movie_id)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if profile.favorite_movies.filter(id=movie_id).exists():
        profile.favorite_movies.remove(movie)
    else:
        profile.favorite_movies.add(movie)
    return redirect('movie_detail', movie_id=movie_id)


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request, 'streaming/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'streaming/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')
