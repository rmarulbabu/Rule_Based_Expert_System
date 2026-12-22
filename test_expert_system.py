import unittest
from expert_system import prove


class TestExpertSystem(unittest.TestCase):
    def test_eligible(self):
        self.assertTrue(prove('eligible_for_placement'))

    def test_not_provable(self):
        self.assertFalse(prove('needs_extra_practice'))


if __name__ == '__main__':
    unittest.main()
