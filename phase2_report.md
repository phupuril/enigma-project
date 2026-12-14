# Phase 2 Report

Name : Puril Injun 
ID : 6810545875

## Intercept A

I used WETTERVORHERSAGE as the crib and removed the positions
where a letter would encrypt to itself.

The possible offsets were 0, 2, 3, 4, 7, 8, 11 and 13.

I tested all 17,576 starting positions with rotor order I-II-III
and no plugboard. Only MCK at offset 0 matched the crib.
Checking the other offsets gave no additional matches.

Decrypted message: WETTERVORHERSAGEFOLGTAMMORGEN

I encrypted the result again using MCK and got the original
ciphertext back.

I also tried using only WE as the crib at offset 0 and found
25 candidates instead of just one.

## Intercept B

For this case, I tried AAA, PRA and ZZZ as the starting positions.
I chose E as the test letter because it had the highest degree of 5.

I tested 26 possible partners for each starting position,
giving 78 guesses in total.

Only one partial stop survived.

- Starting positions: PRA
- Test letter: E
- Guessed partner: N
- Plugboard pairs: AT, EN, RS
- Fixed letters: B, C, F, H, L, O, U
- Checked edges: 13
- Unchecked edges: 3

I used CandidateChecker with PRA and the three plugboard pairs,
leaving the other letters unchanged.

Decrypted message: WETTERVORHERSAGEFOLGTAMMORGEN

The result matched the crib and gave the same message as Intercept A.

## Timing

I compared two methods using Intercept A at offset 0.
Both methods tested 17,576 keys on my MacBook.

| Method | Time |
|---|---|
| One machine per key | 0.5327 seconds |
| One machine per character | 4.272 seconds |

Both methods found MCK. The first method was about 8 times faster
because it avoided creating a new machine for every character.

## Reflection

The biggest difference I noticed was when I changed the crib
from WETTERVORHERSAGE to WE. The number of matching keys
increased from 1 to 25.

I also learned that finding a partial stop does not guarantee
that the whole plugboard is correct. In Intercept B, there were
still 3 unchecked edges, so I had to test the settings again
using the full message.

Testing each function separately helped me check the results
before running the whole program.