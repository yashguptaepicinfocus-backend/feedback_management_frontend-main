from django.urls import path
from .views import *

urlpatterns = [
    path('', home_page, name = 'home_page'), # This is the url for home page
]