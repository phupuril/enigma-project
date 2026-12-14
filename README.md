# Enigma Project

Name : Puril Injun
ID : 6810545875

## Phase 1

I made a simple Enigma simulator using Python and OOP.
The program can encrypt and decrypt messages using the same starting settings.

## How to run

Use Python 3.10 or later.

```bash
python3 enigma.py
```

Enter the starting positions, plugboard pairs and a message.
Leave the plugboard blank if you don't want to use it.

Example:

```
Starting windows [AAA]: AAA
Plugboard pairs (e.g. AB CD):
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK
```

To decrypt the message, run the program again with AAA and enter ILBDAAMTAZ without any plugboard pairs.

## Testing

I tested each part separately and compared the results with the expected outputs. I also added 6 tests in test_enigma_student.py.

```bash
python3 -m doctest -v enigma_starter_simplified.py
python3 -m unittest -v
```

## Limitations

- Only English letters A-Z are processed.
- All ring settings are fixed at A.
- Only rotors I, II, III and reflector B are used.
- The plugboard supports up to 10 pairs.