from django.test import TestCase
from django.urls import reverse
from django.db.models.deletion import ProtectedError

from .models import Category, Tag, Product


class ProductCatalogueTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.power_tools = Category.objects.create(name="Power Tools")
        cls.hand_tools = Category.objects.create(name="Hand Tools")

        cls.cordless = Tag.objects.create(name="Cordless")
        cls.professional = Tag.objects.create(name="Professional")

        cls.drill = Product.objects.create(
            name="Cordless Drill",
            description="Battery powered DRILL.",
            category=cls.power_tools
        )
        cls.drill.tags.add(cls.cordless, cls.professional)

        cls.driver = Product.objects.create(
            name="Impact Driver",
            description="Portable impact driver.",
            category=cls.power_tools
        )
        cls.driver.tags.add(cls.cordless)

        cls.hammer = Product.objects.create(
            name="Hammer",
            description="Steel claw hammer.",
            category=cls.hand_tools
        )
        cls.hammer.tags.add(cls.professional)

        cls.wrench = Product.objects.create(
            name="Wrench",
            description="Adjustable steel wrench.",
            category=cls.hand_tools
        )

    def test_catalogue_accessible(self):
        response = self.client.get(reverse("product_list"))
        self.assertEqual(response.status_code, 200)

    def test_unfiltered_catalogue(self):
        response = self.client.get(reverse("product_list"))
        self.assertQuerySetEqual(
            response.context["products"],
            [self.drill, self.hammer, self.driver, self.wrench]
        )

    def test_description_search(self):
        response = self.client.get(
            reverse("product_list"),
            {"search": "drill"}
        )
        self.assertQuerySetEqual(
            response.context["products"], [self.drill]
        )

    def test_category_filter(self):
        response = self.client.get(
            reverse("product_list"),
            {"category": "Hand Tools"}
        )
        self.assertQuerySetEqual(
            response.context["products"],
            [self.hammer, self.wrench]
        )

    def test_single_tag_filter(self):
        response = self.client.get(
            reverse("product_list"),
            {"tags": "Cordless"}
        )
        self.assertQuerySetEqual(
            response.context["products"],
            [self.drill, self.driver]
        )

    def test_multiple_tags_and_duplicate_prevention(self):
        response = self.client.get(
            reverse("product_list"),
            {"tags": ["Cordless", "Professional"]}
        )
        self.assertQuerySetEqual(
            response.context["products"],
            [self.drill, self.hammer, self.driver]
        )

    def test_combined_filters(self):
        response = self.client.get(
            reverse("product_list"),
            {
                "search": "drill",
                "category": "Power Tools",
                "tags": ["Cordless"]
            }
        )
        self.assertQuerySetEqual(
            response.context["products"], [self.drill]
        )

    def test_conflicting_filters(self):
        response = self.client.get(
            reverse("product_list"),
            {
                "search": "drill",
                "category": "Hand Tools"
            }
        )
        self.assertEqual(len(response.context["products"]), 0)

    def test_no_results(self):
        response = self.client.get(
            reverse("product_list"),
            {"search": "nonexistent"}
        )
        self.assertEqual(len(response.context["products"]), 0)

    def test_optional_tags(self):
        self.assertEqual(self.wrench.tags.count(), 0)

    def test_category_deletion_protected(self):
        with self.assertRaises(ProtectedError):
            self.power_tools.delete()

    def test_filter_retention(self):
        response = self.client.get(
            reverse("product_list"),
            {
                "search": "drill",
                "category": "Power Tools",
                "tags": ["Cordless"]
            }
        )

        self.assertEqual(response.context["search"], "drill")
        self.assertEqual(
            response.context["selected_category"], "Power Tools"
        )
        self.assertEqual(
            response.context["selected_tags"], ["Cordless"]
        )