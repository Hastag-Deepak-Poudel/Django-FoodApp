from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import AddItem
from django.contrib.auth.decorators import login_required

@login_required(login_url='login') 
def show_items(request):
    items = Post.objects.all()
    return render(request, 'food/index.html', {'items' : items})

def food_detail(request, pk):
    item = get_object_or_404(Post, pk=pk)
    return render(request, 'food/detail.html', {'item': item})

@login_required
def add_food(request):
    if request.method == 'POST':
        form = AddItem(request.POST)
        if form.is_valid():
            food = form.save(commit=False)
            food.user = request.user  
            food.save()
            return redirect('show_items')
    else:
        form = AddItem()  

    return render(request, 'food/add_food.html', {'form': form})


def food_update(request, pk):
    item = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        form = AddItem(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('show_items')
    else:
        form = AddItem(instance=item)

    return render(request, 'food/update_food.html', {
        'form': form,
        'item': item
    })


def food_delete(request, pk):

    obj = Post.objects.get(pk=pk)

    if request.method == "POST":
        obj.delete()
        return redirect('show_items')

    return render(request, 'food/confirm_delete.html', {'obj': obj})