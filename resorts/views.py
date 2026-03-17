from rest_framework import generics
from .models import Resort, Booking
from .serializers import ResortListSerializer, BookingSerializer
from django_filters.rest_framework import DjangoFilterBackend
from .filters import ResortFilter
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

# --- Представления для Курортов ---

class ResortDetailView(generics.RetrieveAPIView):
    """Детальная информация об одном объекте"""
    queryset = Resort.objects.filter(is_active=True)
    serializer_class = ResortListSerializer

class ResortListView(generics.ListAPIView):
    """Список всех курортов с фильтрацией"""
    queryset = Resort.objects.filter(is_active=True)
    serializer_class = ResortListSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ResortFilter

# --- Представление для Бронирования ---

@method_decorator(csrf_exempt, name='dispatch')
class BookingCreateView(generics.CreateAPIView):
    """Создание заявки на бронирование"""
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    # Добавим явную проверку, чтобы разрешить POST без проблем
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)