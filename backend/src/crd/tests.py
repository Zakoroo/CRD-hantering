from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import Tag, Product, Requirement


class RequirementTests(APITestCase):

    def setUp(self):
        """
        This runs BEFORE every single test method.
        We create the 'dependency' data (Tags/Products) here so we don't
        have to repeat it in every test.
        """
        # Create 2 Tags
        self.tag_security = Tag.objects.create(name="Security", color="#FF0000")
        self.tag_ux = Tag.objects.create(name="UX", color="#00FF00")

        # Create 2 Products
        self.product_mobile = Product.objects.create(title="Mobile App")
        self.product_web = Product.objects.create(title="Web Portal")

        # Define the base URL for requirements (assumes router registers 'requirements')
        # You can also use the string "/requirements/" directly if you prefer.
        self.url = reverse("requirement-list")

    def test_create_must_requirement(self):
        """
        Goal: Create a MUST item.
        Expectation: It should auto-generate a groupId (e.g., 1).
        """
        data = {
            "title": "Fast Login",
            "importance": "MUST",
            "tagsIds": [self.tag_security.id],
            "productIds": [self.product_mobile.id],
            "attachments": "spec.pdf",
        }

        # Make the POST request
        response = self.client.post(self.url, data, format="json")

        # 1. Check HTTP Status Code (201 Created)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # 2. Check Logic: groupId should NOT be None
        self.assertIsNotNone(response.data["groupId"])
        self.assertEqual(response.data["groupId"], 1)

    def test_create_architecture_requirement(self):
        """
        Goal: Create an ARCHITECTURE item.
        Expectation: groupId must be None (null).
        """
        data = {
            "title": "Auth Architecture",
            "importance": "ARCHITECTURE",
            "tagsIds": [self.tag_security.id],
            "productIds": [self.product_mobile.id],
        }

        response = self.client.post(self.url, data, format="json")

        # 1. Check Status
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # 2. Check Logic: groupId should be None
        self.assertIsNone(response.data["groupId"])

    def test_link_child_to_parent(self):
        """
        Goal: Link a child requirement to a parent architecture.
        Expectation: Child has 'architectureIds', Parent has 'requirementIds'.
        """
        # 1. Create the items directly in DB (faster than API calls)
        parent = Requirement.objects.create(
            title="Parent Arch", importance="ARCHITECTURE"
        )
        child = Requirement.objects.create(
            title="Child Req", importance="MUST", groupId=5
        )

        # 2. Send PATCH request to Child to link it to Parent
        patch_url = f"{self.url}{child.id}/"
        data = {"architectureIds": [parent.id]}

        response = self.client.patch(patch_url, data, format="json")

        # 3. Verify Response (Child side)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["architectureIds"], [parent.id])

        # 4. Verify Database (Parent side)
        # We refresh the parent from DB to see if it knows about the child
        parent.refresh_from_db()
        # Note: We check the Reverse Relation using the model logic
        self.assertIn(child, parent.requirement_set.all())

    def test_filter_by_multiple_products(self):
        """
        Goal: Search for requirements belonging to Product 1 OR Product 2.
        """
        # Create 3 Requirements
        # Req 1 -> Mobile
        r1 = Requirement.objects.create(title="R1", importance="MUST")
        r1.products.add(self.product_mobile)

        # Req 2 -> Web
        r2 = Requirement.objects.create(title="R2", importance="MUST")
        r2.products.add(self.product_web)

        # Req 3 -> No Product (Should not appear in results)
        r3 = Requirement.objects.create(title="R3", importance="MUST")

        # Make request with filter
        filter_url = (
            f"{self.url}?product={self.product_mobile.id},{self.product_web.id}"
        )
        response = self.client.get(filter_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # We expect 2 items (R1 and R2), R3 should be excluded
        self.assertEqual(len(response.data), 2)

    def test_delete_requirement(self):
        """
        Goal: Delete an item.
        Expectation: 204 No Content, and 404 if we try to get it again.
        """
        # Create item
        item = Requirement.objects.create(title="To Delete", importance="COULD")

        # Delete it
        delete_url = f"{self.url}{item.id}/"
        response = self.client.delete(delete_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        # Verify it is gone from DB
        exists = Requirement.objects.filter(id=item.id).exists()
        self.assertFalse(exists)
