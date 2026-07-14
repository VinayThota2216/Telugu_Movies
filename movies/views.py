from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse,JsonResponse
from movies.models import *
from .forms import MovieUploadForm
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q,F
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator


# Create your views here.



def guidelines(request):
    return render(request, "guidelines.html")




@login_required(login_url='login')
def home(request):

    movies = Movie.objects.filter(
        status="Approved"
    ).select_related("uploaded_by")

    paginator = Paginator(movies, 12)

    page = request.GET.get("page")

    movies = paginator.get_page(page)

    favorite_ids = []

    if request.user.is_authenticated:
        favorite_ids = Favorite.objects.filter(
            user=request.user
        ).values_list("movie_id", flat=True)

    return render(request, "home.html", {
        "movies": movies,
        "favorite_ids": favorite_ids,
    })

def intro(request):
    return render(request, "intro.html")



def movie_list(request):
    return HttpResponse('Hello')

def movie_details(request, id):

    movie = get_object_or_404(Movie, id=id)

    return render(request, "movie_detail.html", {"movie": movie})


def search_movies(request):

    query = request.GET.get("q", "")

    if query:
        movies = Movie.objects.filter(
            Q(title__icontains=query) |
            Q(genre__icontains=query) |
            Q(language__icontains=query)
        )
    else:
        movies = Movie.objects.none()

    return render(
        request,
        "search_results.html",
        {
            "movies": movies,
            "query": query
        }
    )


def category_movies(request, genre):

    movies = Movie.objects.filter(genre__iexact=genre)

    return render(request,"category.html",{"movies": movies, "genre": genre})



@login_required
@require_POST
def add_favorite(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    Favorite.objects.get_or_create(
        user=request.user,
        movie=movie
    )

    return redirect("home")


@login_required
def remove_favorite(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    Favorite.objects.filter(
        user=request.user,
        movie=movie
    ).delete()

    return redirect("home")



@login_required
def favorite_list(request):

    favorites = Favorite.objects.filter(user=request.user)

    return render(request,"favorites.html",{"favorites": favorites})

@login_required
def watch_movie(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    WatchHistory.objects.update_or_create(
        user=request.user,
        movie=movie,
        defaults={
            "last_position": 0
        }
    )

    return redirect("movie_detail", id=movie.id)



@login_required
def watch_history(request):

    history = WatchHistory.objects.filter(
        user=request.user
    ).order_by("-watched_at")

    return render(
        request,
        "watch_history.html",
        {
            "history": history
        }
    )

@login_required
def continue_watching(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    history = WatchHistory.objects.filter(
        user=request.user,
        movie=movie
    ).first()

    return render(
        request,
        "continue_watching.html",
        {
            "movie": movie,
            "history": history
        }
    )





@login_required
def upload_video(request):

    if request.method == "POST":

        form = MovieUploadForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            movie = form.save(commit=False)

            movie.uploaded_by = request.user

            movie.status = "Pending"

            movie.save()

            messages.success(
                request,
                "Video uploaded successfully. Waiting for admin approval."
            )

            return redirect("my_videos")

    else:

        form = MovieUploadForm()

    return render(
        request,
        "upload_video.html",
        {
            "form": form
        }
    )



@login_required
def my_videos(request):

    movies = Movie.objects.filter(
        uploaded_by=request.user
    )

    return render(
        request,
        "my_videos.html",
        {
            "movies": movies
        }
    )



@login_required
def play_video(request, movie_id):

    movie = get_object_or_404(
        Movie,
        id=movie_id,
        status="Approved"
    )

    Movie.objects.filter(
        id=movie_id).update(
        views=F("views")+1)

    return render(
        request,
        "watch_video.html",
        {
            "movie": movie
        }
    )



@staff_member_required
def pending_videos(request):

    movies = Movie.objects.filter(status="Pending").order_by("-created_at")

    return render(
        request,
        "admin_videos.html",
        {
            "movies": movies
        }
    )





@staff_member_required
def approve_video(request, movie_id):

    movie = get_object_or_404(
        Movie,
        id=movie_id
    )

    movie.status = "Approved"

    movie.save()

    return redirect("pending_videos")







@staff_member_required
def reject_video(request, movie_id):

    movie = get_object_or_404(
        Movie,
        id=movie_id
    )

    movie.status = "Rejected"

    movie.save()

    return redirect("pending_videos")