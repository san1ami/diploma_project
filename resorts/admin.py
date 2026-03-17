from django.contrib import admin
from .models import Region, Category, Resort, ResortImage , Region, Booking # Добавь Booking

# Позволяет добавлять фото прямо внутри страницы пансионата
class ResortImageInline(admin.TabularInline):
    model = ResortImage
    extra = 3 # Сколько пустых полей для фото выводить по умолчанию

@admin.register(Resort)
class ResortAdmin(admin.ModelAdmin):
    list_display = ('title', 'region', 'category', 'price_per_night', 'is_active')
    list_filter = ('region', 'category', 'is_active')
    search_fields = ('title', 'description')
    inlines = [ResortImageInline]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'resort_name', 'user_phone', 'created_at')
    readonly_fields = ('created_at',) # Чтобы дату нельзя было подделать

    
admin.site.register(Region)
admin.site.register(Category)