from django.urls import path
from .views import ResortListView, ResortDetailView, BookingCreateView

urlpatterns = [
    path('resorts/', ResortListView.as_view(), name='resort-list'),
    path('resorts/<int:pk>/', ResortDetailView.as_view(), name='resort-detail'),
    path('bookings/', BookingCreateView.as_view(), name='create-booking'),
]
