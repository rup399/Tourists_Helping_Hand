from django.urls import path
from . import views

urlpatterns = [
    path('', views.shoppingmalls, name='shoppingmalls'),
    path('<int:id>/', views.shoppingmall, name='shoppingmall'),
]
