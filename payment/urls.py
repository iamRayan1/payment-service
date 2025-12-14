from django.urls import path
from . import views

# root-url = api
urlpatterns = [
    path('payments/',views.PaymentCreateView.as_view()),
]