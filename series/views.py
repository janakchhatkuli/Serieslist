from django.shortcuts import render
from .models import Series

def series_list(request):
    series = Series.objects.all()
    return render(request, 'series_list.html', {'series': series})
