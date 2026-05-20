from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/save-state/', views.save_state, name='save_state'),
    path('api/load-state/', views.load_state, name='load_state'),
]
