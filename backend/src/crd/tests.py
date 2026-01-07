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
    
    def test_failsafe_logic(self):
        """
        Goal: Verify strict rules for SHOULD/COULD requirements.
        1. Must provide groupId.
        2. Group must already have a MUST.
        3. Cannot duplicate importance (e.g., two SHOULDs in one group).
        """
        
        # --- Scenario 1: Fail because no groupId provided ---
        data_no_group = {
            "title": "Invalid Should",
            "importance": "SHOULD",
            # "groupId" is missing
        }
        resp_no_group = self.client.post(self.url, data_no_group, format="json")
        self.assertEqual(resp_no_group.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("groupId", resp_no_group.data)

        # --- Scenario 2: Fail because group exists but has no MUST ---
        # We pick an arbitrary groupId (e.g., 999) that doesn't exist or has no MUST
        data_orphaned = {
            "title": "Orphaned Should",
            "importance": "SHOULD",
            "groupId": 999 
        }
        resp_orphaned = self.client.post(self.url, data_orphaned, format="json")
        self.assertEqual(resp_orphaned.status_code, status.HTTP_400_BAD_REQUEST)
        # Expecting error about missing MUST
        self.assertIn("importance", resp_orphaned.data) 
        
        # --- Scenario 3: Success Case ---
        # First, we manually create a valid MUST requirement in DB to establish the group
        valid_group_id = 10
        Requirement.objects.create(
            title="Parent MUST", 
            importance="MUST", 
            groupId=valid_group_id
        )

        # Now try adding the SHOULD again to this valid group
        data_success = {
            "title": "Valid Should",
            "importance": "SHOULD",
            "groupId": valid_group_id
        }
        resp_success = self.client.post(self.url, data_success, format="json")
        self.assertEqual(resp_success.status_code, status.HTTP_201_CREATED)

        # --- Scenario 4: Fail because of Duplicate ---
        # Try adding ANOTHER 'SHOULD' to the same group
        data_duplicate = {
            "title": "Duplicate Should",
            "importance": "SHOULD",
            "groupId": valid_group_id
        }
        resp_duplicate = self.client.post(self.url, data_duplicate, format="json")
        self.assertEqual(resp_duplicate.status_code, status.HTTP_400_BAD_REQUEST)
        # Expecting error about duplicate importance
        self.assertIn("importance", resp_duplicate.data)
