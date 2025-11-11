from django.shortcuts import render
from .models import Movie
from .forms import MovieForm
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
# Create your views here.
def movie_list(request):
    movies=Movie.objects.all()
    return render(request, 'movie_list.html', {'movies': movies})
def movie_detail(request, movie_id):
    movie=Movie.objects.get(id=movie_id)
    return render(request, 'movie_detail.html', {'movie': movie})
def add_movie(request):
    if request.method == 'POST':
        form=MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form=MovieForm()
    return render(request, 'add_movie.html', {'form': form})
def update_movie(request, movie_id):
    movie=get_object_or_404(Movie, id=movie_id)
    if request.method == 'POST':
        form=MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('movie_detail', movie_id=movie.id)
    else:
        form=MovieForm(instance=movie)
    return render(request, 'update_movie.html', {'form': form, 'movie': movie})