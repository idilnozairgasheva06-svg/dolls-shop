from django.urls import path
from . import views

urlpatterns = [
    path('', views.doll_list, name='doll_list'),
    path('create-doll', views.create_doll, name='doll_create'),
    path('update-doll/<int:pk>', views.update_doll, name='doll_update'),
    path('delete-doll/<int:pk>', views.delete_doll, name='doll_delete'),
]