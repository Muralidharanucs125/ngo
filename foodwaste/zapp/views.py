from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import FoodPost


def home(request):
    return render(request, 'home.html')


@login_required
def post_food(request):
    if request.method == 'POST':
        FoodPost.objects.create(
            hotel=request.user,
            food_name=request.POST['food_name'],
            quantity=request.POST['quantity'],
            description=request.POST['description'],
            lat=request.POST['lat'],
            lng=request.POST['lng'],
            available_until=request.POST['available_until'],
        )
        return redirect('/')
    return render(request, 'post.html')


@login_required
def ngo_dashboard(request):
    foods = FoodPost.objects.filter(
        status='POSTED',
        available_until__gt=timezone.now()
    )
    return render(request, 'ngo.html', {'foods': foods})


@login_required
def claim_food(request, id):
    food = FoodPost.objects.get(id=id)
    food.status = 'CLAIMED'
    food.save()
    return redirect('/ngo/')