from django.shortcuts import render
from .models import Tag 


def home(request):
    return render(request, 'index.html')


def tags_list(request):
    tags = Tag.objects.all()
    return render(request, 'tags_list.html', {'tags': tags})