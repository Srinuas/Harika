from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:id>/', views.product_details, name='product_details'),

    # Extra pages
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),

    # Dashboards
    path('vendor_login/', views.vendor_login, name='vendor_login'),
    path('customer_login/', views.customer_login, name='customer_login'),
    path('admin_login/', views.admin_login, name='admin_login'),
]
