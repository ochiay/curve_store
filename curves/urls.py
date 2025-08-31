from django.urls import path
from . import views

app_name = 'curves'

urlpatterns = [
    path('', views.curve_list, name='curve_list'),
    path('<int:id>/', views.curve_detail, name='curve_detail'),
]