from django.shortcuts import render
from .models import Category, Tag, Product


def product_list(request):

    # Retrieve user inputs
    search = request.GET.get("search", "").strip()
    category = request.GET.get("category", "")
    tags = request.GET.getlist("tags")

    # Initialise QuerySet and optimise related data retrieval
    products = Product.objects.select_related(
        "category"
    ).prefetch_related("tags")

    # Filter by description
    if search:
        products = products.filter(
            description__icontains=search
        )

    # Filter by category
    if category:
        products = products.filter(
            category__name=category
        )

    # Filter by selected tags using OR logic
    if tags:
        products = products.filter(
            tags__name__in=tags
        )

    # Remove duplicates and sort alphabetically
    products = products.distinct().order_by("name")

    # Retrieve available filter options
    categories = Category.objects.all().order_by("name")
    available_tags = Tag.objects.all().order_by("name")

    # Prepare context for the template
    context = {
        "products": products,
        "categories": categories,
        "available_tags": available_tags,
        "search": search,
        "selected_category": category,
        "selected_tags": tags,
    }

    return render(
        request,
        "products/product_list.html",
        context
    )