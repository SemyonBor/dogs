from django.shortcuts import render
from .models import Breed,Dog

# Create your views here.
def  main(request):
    breeds = Breed.objects.all()
    return render(request,  'index.html' , {'breeds' :  breeds})

def dogs_list(request, id_breed):
    breeds = Breed.objects.all()
    dogs = Dog.objects.filter(breed_id=id_breed)
    return render(request, 'dogs_list.html', {'breeds': breeds, 'dogs' :  dogs})
