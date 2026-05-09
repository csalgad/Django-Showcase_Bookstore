from django.urls import path
from . import views

app_name = 'showcase'

urlpatterns = [
    path('', views.LandingPageView.as_view(), name='landing'),
    path('about/', views.AboutPageView.as_view(), name='about'),
    path('store/', views.ShowcaseHomeView.as_view(), name='store'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('book/<int:pk>/checkout/', views.checkout, name='checkout'),
    path('order/success/', views.order_success, name='order_success'),
]
