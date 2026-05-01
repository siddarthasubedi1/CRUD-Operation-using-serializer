from django.shortcuts import render
from rest_framework import status
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def product_list(request):
    product = Product.objects.all()
    serializer = ProductSerializer(product, many=True)
    print(serializer, "get product")
    return Response(serializer.data)


@api_view(["GET"])
def category_list(request):
    category = Category.objects.all()
    serializer = CategorySerializer(category, many=True)
    print(category)
    return Response(serializer.data)


@api_view(["PUT"])
def category_update(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    serializer = CategorySerializer(category, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(status=status.HTTP_404_NOT_FOUND)


@api_view(["DELETE"])
def category_delete(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response(
            {"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND
        )

    # 1. Delete the item
    category.delete()

    # 2. Return a success status (204 No Content is standard for deletes)
    return Response(status=status.HTTP_204_NO_CONTENT)


# mix two decorators into one function and use it for both products and categories. This way, we can avoid code duplication and make our code more efficient.
# @api_view(["GET"])
# def general_list(request, type):
#     if type == "products":
#         data = Product.objects.all()
#         serializer = ProductSerializer(data, many=True)
#     elif type == "categories":
#         data = Category.objects.all()
#         serializer = CategorySerializer(data, many=True)
#     return Response(serializer.data)


@api_view(["POST"])
def product_add(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        # Status must be ALL CAPS: HTTP_201_CREATED
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # It is 'serializer.errors' (plural) and status must be HTTP_400_BAD_REQUEST
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def product_update(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    serializer = ProductSerializer(product, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
def product_delete(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    product.delete()
    product.save()
    return Response(status=status.HTTP_204_NO_CONTENT)
