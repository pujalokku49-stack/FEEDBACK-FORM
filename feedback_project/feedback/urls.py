from django.urls import path
from . views import feedback_view,thank_you_view

urlpatterns = [
    path('', feedback_view,name='feedback_form'),
    path('thank-you/',thank_you_view,name='thank_you'),
]