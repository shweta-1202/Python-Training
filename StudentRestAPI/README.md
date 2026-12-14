REST API

1. virtual Enivironment
   python -m venv .venv

2. Install Packages
   pip install Django
   pip install djanorestframework
   pip install mysqlclient

verify
pip freeze

3. create project
   Django-admin startproject student_crud

4. create app
   python manage.py startappstudentsApi

5.Create MySQL Database
Create database studentdb;

6. Configure Database
   student_crud/settings.py

Databases = {
'default' : {
'Engine' : 'Django.db.backends.mysql',
'Name':'studentdb',
'User': 'root',
'Password': 'root'.
'Host':'localhost',
'Port':'3306',
}
}

7. Registeer Installed Apps

INSTALLED_APPS = [
'django.contrib.admin',
'django.contrib.auth',
'django.contrib.contenttypes',
'django.contrib.sessions',
'django.contrib.messages',
'django.contrib.staticfiles',
'rest_framework',
'studentsApi',
]

8. Create Model
   studentsApi/models.py

from django.db import models
class StudentEntity(models.Model):
name = models.Charfield(max_length=100)
email= models.EmailField(unique=True)
course= models.CharField(max_length=100)
age = models.IntegerField()

    def __str__(self):
        return self.name

9. python manage.py makemigrations studentsApi
   python manage.py migrate

10. Create Serializer
    studentsApi/serializers.py

from rest_framework import serializers
from .models import StudentEntity

class StudentEntitySerializer(serializers.ModelSerializer):

    class Meta:
        model = StudentEntity
        fields = '__all__'  #fields that need to Serialize , mention here __all__ will i

11. Create Views
    students/views.py

from rest_framework import viewsets
from .models import StudentEntity
from .serializers import StudentEntitySerializer

class StudentViewSet(viewsets.ModelViewSet):

    queryset = StudentEntity.objects.all()
    serializer_class = StudentEntitySerializer

Get -> Read All

GET(id) -> Read One
POST -> Create
PUT -> update
PATCH -> Partial Update
DELETE -> DELETE

12. Configure App URLs
    studentApi/Urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from.views import StudentViewSet

router = DefaultRouter()
router.register(r'studentsApi', StudentViewSet)

urlpatterns = [
path('', include(router.urls)),
]

13. Msin URL configuration

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
path('admin/', admin.site.urls),
path('api/', include('studentsApi.urls')),
]

14. Register model in Admin

from django.contrib import admin
from .models import StudentEntity

admin.site.register(StudentEntity)

15. Create Migrations
    python manage.py makemigrations

16. Apply Migration
    python manage.py migrate

17. Create Superuser
    python manage.py createsuperuser

18. Run Server
    python manage.py runserver

19. API Endpoints
    GET All Students
    GET
    http://127.0.0.1:8000/api/studentsApi/

GET Single Student
GET
http://127.0.0.1:8000/api/studentsApi/1/

CREATE Student
POST
http://127.0.0.1:8000/api/studentsApi/

UPDATE Student
PUT
http://127.0.0.1:8000/api/studentsApi/2/

DELETE Student
DELETE
http://127.0.0.1:8000/api/studentsApi/2/
