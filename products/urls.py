from django.urls import path
from . import views

urlpatterns = [
    path('', views.fish_list, name='fish_list'),
    path('<int:fish_id>/', views.fish_detail, name='fish_detail'),
]