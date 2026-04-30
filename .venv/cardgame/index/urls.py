from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("new_game/", views.new_game, name="new_game"),
    path("game/<int:game_id>/", views.game_view, name="game_view"),
    path("game/<int:game_id>/hit/", views.hit, name="hit"),
    path("game/<int:game_id>/stand/", views.stand, name="stand"),
]
