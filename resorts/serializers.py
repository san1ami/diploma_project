from rest_framework import serializers
from .models import Region, Category, Resort, ResortImage, Booking

class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ResortImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResortImage
        fields = ['id', 'image', 'is_main']

class ResortListSerializer(serializers.ModelSerializer):
    region = serializers.ReadOnlyField(source='region.name')
    category = serializers.ReadOnlyField(source='category.name')
    main_image = serializers.SerializerMethodField()

    class Meta:
        model = Resort
        fields = ['id', 'title', 'region', 'category', 'price_per_night', 'main_image']

    def get_main_image(self, obj):
        # 1. Пытаемся найти фото с галочкой "Главное"
        image_obj = obj.images.filter(is_main=True).first()
        
        # 2. Если такого нет, берем просто первое попавшееся фото
        if not image_obj:
            image_obj = obj.images.first()
        
        # 3. Если фото вообще есть в базе
        if image_obj and image_obj.image:
            request = self.context.get('request')
            if request is not None:
                # Этот метод сам приклеит http://127.0.0.1:8000
                return request.build_absolute_uri(image_obj.image.url)
            # Если request почему-то не пришел, отдаем хотя бы относительный путь
            return image_obj.image.url
            
        return None
    
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['resort_name', 'user_name', 'user_phone', 'booking_date'] # Укажи поля явно