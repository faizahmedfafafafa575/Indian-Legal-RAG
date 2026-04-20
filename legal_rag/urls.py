from django.contrib import admin
from django.urls import path
from assistant.views import legal_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', legal_dashboard, name='dashboard'),
]