from django.urls import include, path
from . import views

urlpatterns = [
    path("category/", views.category_list, name="category-list"),
    path("category/<int:pk>/update/", views.category_update, name="category-update"),
    path("category/<int:pk>/delete/", views.category_delete, name="category-delete"),
    path("product/", views.product_list, name="product-list"),
    # path("list/<str:type>/", views.general_list, name="general-list"),
    path("product/add/", views.product_add, name="product-add"),
    path("product/<int:pk>/update/", views.product_update, name="product-update"),
    path("product/<int:pk>/delete/", views.product_delete, name="product-delete"),
]
