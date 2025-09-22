from django.shortcuts import render
from car.models import Category, Company, Car
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters 
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from car.serializer import CategorySerializer, CategoryRetrieveUpdateDestroySerializer, CompanySerializer, CompanyRetrieveUpdateDestroySerializer, CarSerailizer, CarRetrieveUpdateDestroySerializer



class CategoryListCreate(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    search_feilds = ['name']


class CategoryRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryRetrieveUpdateDestroySerializer
    search_feilds = ['name']


class CompanyListCreate(ListCreateAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    search_feilds = ['name']


class CompanyRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanyRetrieveUpdateDestroySerializer
    search_feilds = ['name']


class CarListCreate(ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerailizer
    filterset_fields = ['category', 'company']
    search_fields = ['name']
    ordering_fields = ['price', 'score']


class CarRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarRetrieveUpdateDestroySerializer
    filterset_fields = ['category', 'company']
    search_fields = ['name']
    ordering_fields = ['price', 'score']