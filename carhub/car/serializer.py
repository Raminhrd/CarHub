from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from car.models import Category, Company, Car



class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class CategoryRetrieveUpdateDestroySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class CompanySerializer(ModelSerializer):
    class Meta:
        model = Company
        fields = ['id', 'name', 'create_at', 'description']


class CompanyRetrieveUpdateDestroySerializer(ModelSerializer):
    class Meta:
        model = Company
        fields = ['id', 'name', 'create_at', 'description']


class CarSerailizer(ModelSerializer):
    category_name = serializers.CharField(source= "category.name", read_only=True)
    company_name = serializers.CharField(source= "company.name", read_only=True)

    class Meta:
        model = Car
        fields = ['id', 'name', 'company','company_name', 'category','category_name', 'picture', 'description', 'price', 'model', 'score']


class CarRetrieveUpdateDestroySerializer(ModelSerializer):
    class Meta:
        model = Car
        fields = ['id', 'name', 'company', 'category', 'picture', 'description', 'price', 'model', 'score']