from django.contrib import admin
from django.urls import path, include
from taomlar.views import TaomListView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TaomListView.as_view(), name='home'),
    path('taomlar/', include('taomlar.urls')),
]
