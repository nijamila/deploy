from django.urls import path
from .views import CreateOrder, OrderList

urlpatterns = [
    path('create/', CreateOrder.as_view()),
    path('', OrderList.as_view()),
]
