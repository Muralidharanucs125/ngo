from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('post/', views.post_food),
    path('ngo/', views.ngo_dashboard),
    path('claim/<int:id>/', views.claim_food),
]