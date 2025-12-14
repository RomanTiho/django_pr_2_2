from django.urls import path
from . import views

urlpatterns = [
    path('', views.home,name='home'),
    path('hello/<str:name>/<int:year>/', views.hello_path,name='hello1'),
    path('hello2/',views.hello_get, name='hello2'),
    path('hello3/',views.hello_post, name='hello3'),
    path('comp/',views.compress_view, name='comp'),
    path('decomp/',views.decompress_view, name='decomp'),
]