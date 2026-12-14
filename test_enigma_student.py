import unittest
from enigma_starter_simplified import Plugboard, Rotor, ROTOR_SPECS, make_machine


class TestEnigmaStudent(unittest.TestCase):

    def test_invalid_plugboard(self):
        with self.assertRaises(ValueError):
            Plugboard(("AB", "AC"))

    def test_invalid_position(self):
        machine = make_machine(positions="ABC")
        with self.assertRaises(ValueError):
            machine.set_positions("D1F")
        self.assertEqual(machine.positions, "ABC")

    def test_rotor_inverse(self):
        rotor = Rotor("II", ROTOR_SPECS["II"][0], "E", "M")
        for i in range(26):
            result = rotor.forward(i)
            self.assertEqual(rotor.backward(result), i)

    def test_double_step(self):
        machine = make_machine(positions="ZDV")
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "ZEW")
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "AFX")

    def test_non_letters(self):
        machine = make_machine()
        result = machine.process_text("H!E 12L-L.O")
        self.assertEqual(result, make_machine().process_text("HELLO"))
        self.assertEqual(machine.positions, "AAF")

    def test_round_trip(self):
        pairs = ("AZ", "BY", "CX")
        sender = make_machine(positions="KUQ", pairs=pairs)
        receiver = make_machine(positions="KUQ", pairs=pairs)

        encrypted = sender.process_text("KASETSART")
        decrypted = receiver.process_text(encrypted)

        self.assertEqual(decrypted, "KASETSART")


if __name__ == "__main__":
    unittest.main()