import django_filters
from .models import Resort

class ResortFilter(django_filters.FilterSet):
    class Meta:
        model = Resort
        fields = {
            'region__slug': ['exact'],      # Для страниц Иссык-Куль и Горы
            'category__slug': ['exact'],    # Для кнопок Премиум/Семейный
            'title': ['icontains'],         # Для поиска (icontains — поиск по части слова)
        }