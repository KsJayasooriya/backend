from rest_framework import serializers
from .models import Report, ReportCategory

class ReportCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportCategory
        fields = '__all__'

class ReportSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = Report
        fields = (
            'id', 'user', 'category', 'category_name', 'sub_category', 'subject', 'description',
            'latitude', 'longitude', 'address', 'image', 'status', 'created_at', 'updated_at'
        )
        read_only_fields = ('status', 'user')
