import unittest
from health_record import HealthRecordNode, isHealthRecordSymmetric


def build_list(values):
    if not values:
        return None

    head = HealthRecordNode(values[0])
    current = head

    for value in values[1:]:
        current.next = HealthRecordNode(value)
        current = current.next

    return head


class TestHealthRecordSymmetry(unittest.TestCase):

    # Normal cases
    def test_even_symmetric(self):
        head = build_list([90, 100, 100, 90])
        self.assertTrue(isHealthRecordSymmetric(head))

    def test_odd_symmetric(self):
        head = build_list([80, 95, 110, 95, 80])
        self.assertTrue(isHealthRecordSymmetric(head))

    def test_not_symmetric(self):
        head = build_list([70, 85, 95, 100])
        self.assertFalse(isHealthRecordSymmetric(head))

    # Edge cases
    def test_empty_record(self):
        head = build_list([])
        self.assertTrue(isHealthRecordSymmetric(head))

    def test_single_record(self):
        head = build_list([120])
        self.assertTrue(isHealthRecordSymmetric(head))

    def test_two_different_values(self):
        head = build_list([100, 110])
        self.assertFalse(isHealthRecordSymmetric(head))


if __name__ == "__main__":
    unittest.main()