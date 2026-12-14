import unittest
from bombe_starter_simplified import BombeSimulator, CribMenu


class TestBombeStudent(unittest.TestCase):

    def test_invalid_crib(self):
        with self.assertRaises(ValueError):
            CribMenu("ABC", "HELLO", 0)

    def test_contradiction(self):
        attack = BombeSimulator("BB", "AA")
        menu = attack.menu(0)
        order = ("I", "II", "III")

        with self.assertRaises(ValueError):
            attack.propagate(menu, order, "AAA", "A", "A")

    def test_multiple_candidates(self):
        attack = BombeSimulator("CL", "WE")
        order = ("I", "II", "III")

        matches = attack.search_no_plugboard(
            orders=[order],
            offsets=[0],
            positions=["DPD", "MCK"]
        )

        self.assertEqual(len(matches), 2)


if __name__ == "__main__":
    unittest.main()