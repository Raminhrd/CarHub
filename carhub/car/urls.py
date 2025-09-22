from django.urls import path
from car.views import CategoryListCreate, CategoryRetrieveUpdateDestroy, CompanyListCreate, CompanyRetrieveUpdateDestroy, CarListCreate, CarRetrieveUpdateDestroy


urlpatterns = [
    path('create-list', CarListCreate.as_view()),
    path('retrieve-update-destroy/<str:pk>', CarRetrieveUpdateDestroy.as_view()),
    path('category-create-list', CategoryListCreate.as_view()),
    path('category-retrieve-update-destroy/<str:pk>', CategoryRetrieveUpdateDestroy.as_view()),
    path('company-create-list', CompanyListCreate.as_view()),
    path('company-retrieve-update-destroy/<str:pk>', CompanyRetrieveUpdateDestroy.as_view()),
]