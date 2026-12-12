from django.shortcuts import render, redirect, get_object_or_404
from .models import Brand, Doll


def doll_list(request):
    doll = Doll.objects.all()
    return render(request, 'dolls/list.html', {'doll': doll})


def create_doll(request):
    if request.method == 'POST':
        Doll.objects.create(
            brand_id=request.POST.get('brand'),     
            model=request.POST.get('model'),
            year=request.POST.get('year'),
            price=request.POST.get('price'),
            photo=request.FILES.get('photo'),       
        )
        return redirect('doll_list')

    brands = Brand.objects.all()                     
    return render(request, 'dolls/create.html', {'brands': brands})


def update_doll(request, pk):
    doll = get_object_or_404(Doll, pk=pk)

    if request.method == 'POST':
        doll.brand_id = request.POST.get('brand')
        doll.model = request.POST.get('model')
        doll.year = request.POST.get('year')
        doll.price = request.POST.get('price')
        if request.FILES.get('photo'):               
            doll.photo = request.FILES.get('photo')
        doll.save()
        return redirect('doll_list')

    brands = Brand.objects.all()
    return render(request, 'dolls/update.html', {'doll': doll, 'brands': brands})


def delete_doll(request, pk):
    doll = get_object_or_404(Doll, pk=pk)
    if request.method == 'POST':
        doll.delete()
        return redirect('doll_list')

    return render(request, 'dolls/delete.html', {'doll': doll})