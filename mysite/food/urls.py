from django.urls import path
from . import views

urlpatterns = [
    # Show all items
    path('', views.show_items, name='show_items'),
    
    # Details of item
    path('items/<int:pk>/', views.food_detail, name='food_detail'),

    # Add New Item
    path('add_food/', views.add_food, name='add_food'),

    # Update Item
    path('update/<int:pk>', views.food_update, name='food_update'),
    
    # Delete Item
    path('delete/<int:pk>', views.food_delete, name='food_delete'),
]
