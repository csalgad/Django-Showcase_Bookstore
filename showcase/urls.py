from django.urls import path
from . import views

app_name = 'showcase'

urlpatterns = [
    path('', views.ShowcaseHomeView.as_view(), name='home'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
]
