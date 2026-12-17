from django.test import TestCase
from .models import Member


class MemberTestCase(TestCase):
    def setUp(self):
        self.member = Member.objects.create(
            name="Aarav Sharma",
            age=24,
            city="Mumbai",
            membership_type="MONTHLY",
            personal_trainer=True,
            month="DEC",
        )

    def test_member_created(self):
        self.assertEqual(Member.objects.count(), 1)
        self.assertEqual(self.member.name, "Aarav Sharma")