🚗 CarHuub — Car Catalog & Dealership API

A modern Django REST API for managing, browsing, and filtering car listings.
Includes car categories, companies, pricing, and advanced API endpoints for filtering and ordering.

🚀 Overview

CarHuub is a dynamic and scalable web API that allows you to:

Manage car brands, categories, and individual car models

Filter and search cars by price, model, company, or rating

Expose fully RESTful endpoints for developers and front-end integration

Whether you’re building an auto-dealership system, a rental platform, or a car showcase, CarHuub is your starting engine 🏁

🧩 Project Structure
App	Description
car	Core app handling categories, companies, and car data
🏎️ Models
🏷️ Category
class Category(models.Model):
    name = models.CharField(max_length=30)


Simple grouping for cars (e.g. SUV, Sedan, Electric).

🏭 Company
class Company(models.Model):
    name = models.CharField(max_length=30)
    create_at = models.DateField()
    description = models.TextField(null=True, blank=True)


Represents each car manufacturer or brand (e.g. BMW, Toyota, Tesla).

🚘 Car
class Car(models.Model):
    name = models.CharField(max_length=50)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    picture = models.ImageField(upload_to="cars/", null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    model = models.PositiveIntegerField(null=True, blank=True)
    score = models.PositiveIntegerField(validators=[MaxValueValidator(5), MinValueValidator(0)])


Each car includes:

🏷️ Name

🏢 Company

🧩 Category

💰 Price

⭐ Rating

📸 Image support

🧠 Serializers
Serializer	Purpose
CategorySerializer	Serialize and validate category data
CompanySerializer	Handle company CRUD
CarSerializer	Serialize cars with nested company/category names
CarRetrieveUpdateDestroySerializer	Detailed single-car management

Example of nested fields:

category_name = serializers.CharField(source="category.name", read_only=True)
company_name = serializers.CharField(source="company.name", read_only=True)

⚙️ Views
Category Endpoints

CategoryListCreate — List or create categories

CategoryRetrieveUpdateDestroy — Retrieve, update, or delete a specific category

Company Endpoints

CompanyListCreate — List or create car companies

CompanyRetrieveUpdateDestroy — Manage company records

Car Endpoints

CarListCreate — List or create cars

🔍 Searchable by name

🏷️ Filterable by category and company

⚖️ Orderable by price and score

CarRetrieveUpdateDestroy — Retrieve, update, or delete specific car

🌐 URL Patterns
Method	Endpoint	Description
GET/POST	/create-list	List or add new car
GET/PUT/DELETE	/retrieve-update-destroy/<pk>	Manage specific car
GET/POST	/category-create-list	Manage categories
GET/PUT/DELETE	/category-retrieve-update-destroy/<pk>	Edit or delete category
GET/POST	/company-create-list	Manage car companies
GET/PUT/DELETE	/company-retrieve-update-destroy/<pk>	Edit or delete company
🧭 Filtering & Ordering

CarHuub integrates Django Filter Backend and SearchFilter for flexible querying:

/create-list?search=BMW
/create-list?ordering=price
/create-list?category=2&company=1


Examples:

🔍 /create-list?search=Tesla → Find cars by name

⚖️ /create-list?ordering=-price → Sort by highest price

🧩 /create-list?category=3 → Filter by category ID

💾 Example JSON Response
{
  "id": 12,
  "name": "BMW X6",
  "company": 2,
  "company_name": "BMW",
  "category": 1,
  "category_name": "SUV",
  "price": "125000.00",
  "model": 2024,
  "score": 5
}

🧰 Tech Stack
Tool	Description
🐍 Python	Core language
🦄 Django	Backend framework
⚙️ Django REST Framework	API architecture
🧮 Django Filters	Search and ordering
🗃️ SQLite	Database
🌍 Pillow	Image handling for car pictures
🧠 Key Features

✅ Car management system (CRUD)
✅ Company and category control
✅ Image upload support
✅ Filter, search, and order cars
✅ REST API ready for frontend or mobile apps

🧩 Example API Workflow

1️⃣ Add a car company

POST /company-create-list
{
  "name": "Mercedes-Benz",
  "create_at": "2020-03-15",
  "description": "Luxury German automaker"
}


2️⃣ Add a car model

POST /create-list
{
  "name": "C-Class",
  "company": 1,
  "category": 2,
  "price": "87000.00",
  "model": 2023,
  "score": 5
}


3️⃣ Search all Mercedes cars

GET /create-list?search=Mercedes
