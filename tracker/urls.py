from django.urls import path
from .import views 
urlpatterns = [
    path("" , views.home , name = 'home'),
    path("add/" , views.add_transaction , name = 'add'),
    path ('delete/<int:id>/', views.delete_transaction,name='delete'),
    path('filter/',views.filter_category,name='filter')
]

