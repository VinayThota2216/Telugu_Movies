from django.urls import path
from movies.views import *

urlpatterns = [
    # Home
    path('home/', home, name='home'),

    # Movies
    path('movies/', movie_list, name='movie_list'),
    path('movie/<int:id>/', movie_details, name='movie_detail'),

    # Search
    path('search/', search_movies, name='search'),

    # Categories
    path('category/<str:genre>/', category_movies, name='category_movies'),

    # Favorites
    path('favorite/add/<int:movie_id>/', add_favorite, name='add_favorite'),
    path('favorite/remove/<int:movie_id>/', remove_favorite, name='remove_favorite'),
    path('favorites/', favorite_list, name='favorites'),

    # Watch History
    path('watch/<int:movie_id>/', watch_movie, name='watch_movie'),
    path('history/', watch_history, name='watch_history'),
    path('continue/<int:movie_id>/', continue_watching, name='continue_watching'),

    # Upload Video
    path('upload/', upload_video, name='upload_video'),

    # My Uploaded Videos
    path('my-videos/', my_videos, name='my_videos'),

    # Video Player
    path('play/<int:movie_id>/', play_video, name='play_video'),

    # Admin Panel
    path('admin/pending/', pending_videos, name='pending_videos'),
    path('admin/approve/<int:movie_id>/', approve_video, name='approve_video'),
    path('admin/reject/<int:movie_id>/', reject_video, name='reject_video'),



    path("guidelines/", guidelines, name="guidelines"),
]