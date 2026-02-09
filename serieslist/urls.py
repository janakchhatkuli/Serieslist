from django.contrib import admin
from django.urls import path
from series.views import series_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', series_list, name='series-list'),
]
