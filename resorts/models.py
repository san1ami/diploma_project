from django.db import models

class Region(models.Model):
    name = models.CharField(max_length=100, verbose_name="Регион") # Напр: Иссык-Куль, Ош
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Тип объекта")
    # Добавляем slug для фильтрации (например: 'issyk-kul', 'mountains')
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name
    
class Resort(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="resorts")
    region = models.ForeignKey(Region, on_delete=models.CASCADE)  # Связь с регионом
    description = models.TextField(verbose_name="Описание")
    address = models.CharField(max_length=255, verbose_name="Адрес")
    
    # Цена (можно указать минимальную "от ...")
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за сутки (сом)")
    
    # Контакты
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    whatsapp = models.CharField(max_length=20, blank=True, null=True)
    
    # Логические поля
    is_active = models.BooleanField(default=True, verbose_name="Отображать на сайте")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class ResortImage(models.Model):
    resort = models.ForeignKey(Resort, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="resorts/gallery/")
    is_main = models.BooleanField(default=False, verbose_name="Главное фото")

    def __str__(self):
        return f"Фото для {self.resort.title}"
    

class Booking(models.Model):
    resort_name = models.CharField(max_length=255, verbose_name="Пансионат", null=True, blank=True)
# Сделай так же для остальных полей, если хочешь просто проверить связь
    user_name = models.CharField(max_length=100, verbose_name="Имя клиента")
    user_phone = models.CharField(max_length=20, verbose_name="Телефон")
    booking_date = models.DateField(null=True, blank=True, verbose_name="Дата заезда") # Добавили это
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заявки")

    def __str__(self):
        return f"{self.user_name} -> {self.resort_name}"

    class Meta:
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"
