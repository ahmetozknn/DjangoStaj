# notlarim/urls.py
from django.contrib import admin
from django.urls import path, include 
from .views import note_delete,create_todo_list,todo_list,note_update,note_detail
from home.views import home
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('accounts.urls')),
    path('index', todo_list, name='note_index'),
    path('<int:id>/update/', note_update, name='update'),
    path('',home,name='home'),
    path('create/', create_todo_list, name='note_create'),
    path('delete/<int:note_id>/', note_delete, name='note_delete'),
    path('<int:id>/',note_detail, name='note_detail'),
]