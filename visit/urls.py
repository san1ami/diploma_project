from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Сюда мы позже добавим пути для API
    path('api/', include('resorts.urls')), # <--- Добавь эту строку
]

# Это магическая строка, которая заставляет Django "отдавать" картинки из папки media
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)