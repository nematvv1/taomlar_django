from django.urls import path
from .views import *

urlpatterns = [
    path('', TaomListView.as_view(), name='taom_list'),
    path('add/', TaomCreateView.as_view(), name='taom_add'),
    path('<int:pk>/', TaomDetailView.as_view(), name='taom_detail'),
    path('<int:pk>/edit/', TaomUpdateView.as_view(), name='taom_update'),
    path('<int:pk>/delete/', TaomDeleteView.as_view(), name='taom_delete'),
]
