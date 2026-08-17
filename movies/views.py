from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie

# 1. LIST + SEARCH + ADD (POST)
def home(request):
    # Handle search filter
    query = request.GET.get('q', '').strip()
    if query:
        movies = Movie.objects.filter(title__icontains=query)
    else:
        movies = Movie.objects.all()

    # Handle form submission
    if request.method == "POST":
        title = request.POST.get('title', '').strip()
        genre = request.POST.get('genre', '').strip()
        release_year = request.POST.get('release_year')
        personal_rating = request.POST.get('personal_rating')
        watched = request.POST.get('watched') == 'on'

        if title:
            Movie.objects.create(
                title=title,
                genre=genre if genre else None,
                release_year=int(release_year) if release_year else None,
                personal_rating=int(personal_rating) if personal_rating else None,
                watched=watched
            )
            return redirect('home')

    context = {
        'movies': movies,
    }
    return render(request, 'movies/home.html', context)


# 2. TOGGLE WATCHED STATUS
def toggle_watched(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    movie.watched = not movie.watched
    movie.save()
    return redirect('home')


# 3. EDIT MOVIE
def edit_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    if request.method == "POST":
        movie.title = request.POST.get('title', '').strip()
        genre = request.POST.get('genre', '').strip()
        movie.genre = genre if genre else None

        release_year = request.POST.get('release_year')
        movie.release_year = int(release_year) if release_year else None

        personal_rating = request.POST.get('personal_rating')
        movie.personal_rating = int(personal_rating) if personal_rating else None

        movie.watched = request.POST.get('watched') == 'on'
        movie.save()
        return redirect('home')

    return render(request, 'movies/edit_movie.html', {'movie': movie})


# 4. DELETE MOVIE
def delete_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    movie.delete()
    return redirect('home')