"""
URL configuration for webmkt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from mktapp.views import *

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", auth_view,name="auth_view"),
    path("logout/",logout_user,name="logout"),
    path("contact/",contact,name="contact"),
    path("home/", home_view, name="home"),  # Define the "home" route
    path('product/<int:product_id>/', product_detail, name='product_detail'),
    path('buy/', buy_product, name='buy_product'),
    path('preview/', preview_view, name='preview'),
    path('cart/add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
    path('generate_Bill',generate_bill,name="generate_bill"),
    path('search/', search_pd, name='search_pd'),
    path('edit-cart-item/',edit_cart_item, name='edit_cart_item')


]

urlpatterns  += static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

