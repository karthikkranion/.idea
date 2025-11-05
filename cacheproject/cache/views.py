from django.shortcuts import render
from django.core.cache import cache

# Create your views here.
def course(request):
    # mv=cache.get('movies','has_expired')
    # if mv == 'has_expired':
    #     cache.set('movies','the one',60)
    #     mv=cache.get('movies')
    #  mv=cache.get_or_set('movies','Harry Potter',60)
    # data={'movies':'monkey king','year':2021}
    # mv=cache.set_many(data,30)
    # stu=cache.get_many(data)
    cache.clear()
    return render(request,'cache/base.html')