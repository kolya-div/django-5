from django.urls import path
from .views import ab, aj, ak

urlpatterns = [
    path('ab/',ab),
    path('aj/',aj),
    path('ak/',ak)
]