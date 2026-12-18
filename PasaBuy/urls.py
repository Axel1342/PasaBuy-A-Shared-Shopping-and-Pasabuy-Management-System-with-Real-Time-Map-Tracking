from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('orders.urls')),
<<<<<<< HEAD
]
=======
]
>>>>>>> fe3845d (Add parameterized item detail URL)
