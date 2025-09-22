from rest_framework.serializers import ModelSerializer
from car.models import Category, Company, Car



class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        feilds = ['name']


class CategoryRetrieveUpdateDestroySerializer(ModelSerializer):
    class Meta:
        model = Category
        feilds = ['name']


class CompanySerializer(ModelSerializer):
    class Meta:
        model = Company
        feilds = ['name', 'create_at', 'description']


class CompanyRetrieveUpdateDestroySerializer(ModelSerializer):
    class Meta:
        model = Company
        feilds = ['name', 'create_at', 'description']


class CarSerailizer(ModelSerializer):
    class Meta:
        model = Car
        feilds = ['name', 'company', 'category', 'picture', 'description', 'price', 'model', 'score']


class CarRetrieveUpdateDestroySerializer(ModelSerializer):
    class Meta:
        model = Car
        feilds = ['name', 'company', 'category', 'picture', 'description', 'price', 'model', 'score']