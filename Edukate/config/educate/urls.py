from django.urls import path
from .views import index, course, contact, detail, about

urlpatterns = [
    path('', index),
    path('course/', course),
    path('detail/', detail),
    path('about/', about),
    path('contact/', contact),
]