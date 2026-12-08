from django.shortcuts import render, redirect, get_object_or_404
from .models import Item


def home(request):
    return render(request, 'items/home.html')


# CREATE
def add_item(request):
    if request.method == 'POST':
        Item.objects.create(
            item_name=request.POST.get('item_name', '').strip(),
            brand=request.POST.get('brand', '').strip(),
            model_number=request.POST.get('model_number', '').strip(),
            price=request.POST.get('price', '').strip(),
        )
        return redirect('item_list')
    return render(request, 'items/item_form.html', {'title': 'Add Item', 'item': None})


# READ
def item_list(request):
    items = Item.objects.all().order_by('id')
    return render(request, 'items/item_list.html', {'items': items})


# UPDATE
def edit_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.item_name = request.POST.get('item_name', '').strip()
        item.brand = request.POST.get('brand', '').strip()
        item.model_number = request.POST.get('model_number', '').strip()
        item.price = request.POST.get('price', '').strip()
        item.save()
        return redirect('item_list')
    return render(request, 'items/item_form.html', {'title': 'Edit Item', 'item': item})


# DELETE
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.delete()
    return redirect('item_list')
