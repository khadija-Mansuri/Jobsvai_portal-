from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.


def home(request):
    return render(request, 'public-website/home.html')

def health_check(request):
    return JsonResponse({'status': 'ok'})