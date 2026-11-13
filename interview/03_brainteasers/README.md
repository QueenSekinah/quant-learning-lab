# 🧩 Brainteasers & Fermi Estimates

> Brainteasers have become rarer, but logic and estimation questions are still around, especially at trading firms.
> What is tested is **structured thinking under uncertainty**, not memorized knowledge. If you already know a puzzle, say so honestly.
> The interviewer will then pick another one, and you gain trust.

---

## Logic Puzzles

**L1.** 25 horses, a race track for 5 horses, no stopwatch. What is the minimum number of races to find the 3 fastest?
<details><summary>Solution</summary>7. Five heats, then a race of the winners (1st place is now known). The seventh race contains the only candidates for 2nd and 3rd: second and third of the winners' race, first and second from the heat of the runner-up, and the winner of the heat of the third-placed horse.</details>

**L2.** Two identical eggs, 100 floors. Find the highest floor from which an egg does not break, with as few drops as possible in the worst case.
<details><summary>Solution</summary>14. Drop from floor 14, 27, 39, … (gaps of 14, 13, 12, …), because 14 + 13 + … + 1 = 105 ≥ 100. In general you need the n with n(n+1)/2 ≥ number of floors.</details>

**L3.** Two fuses each burn for exactly 60 minutes, but unevenly. How do you measure 45 minutes?
<details><summary>Solution</summary>Light fuse A at both ends and fuse B at one end. When A has burned out (30 min), light the second end of B: 15 more minutes.</details>

**L4.** 12 coins, one is fake (lighter **or** heavier, unknown). A balance scale, 3 weighings. Is it possible?
<details><summary>Solution</summary>Yes. First weighing 4 against 4. Every weighing has 3 outcomes, so 3³ = 27 ≥ 24 cases (12 coins × 2 directions). Derive the concrete strategy yourself – it is a good exercise in case analysis.</details>

**L5.** 100 closed lockers. Person k opens/closes every k-th locker (k = 1 … 100). Which ones are open at the end?
<details><summary>Solution</summary>The perfect squares (10 of them). Only they have an odd number of divisors.</details>

**L6.** 5 rational pirates share 100 gold coins. The oldest proposes a split. With at least 50 % approval it is accepted, otherwise he goes overboard. What does he propose?
<details><summary>Solution</summary>98, 0, 1, 0, 1 (from the oldest down). Backward induction starting from 2 pirates.</details>

**L7.** 100 prisoners stand in a line, each wearing a red or blue hat, and each sees only the hats in front of them. From the back to the front, each calls out a color. How many are guaranteed to survive with the best strategy?
<details><summary>Solution</summary>99. The last one calls out the parity of the red hats they see. Everyone after that can deduce their own color from it.</details>

**L8.** What is the angle between the hands of a clock at 3:15?
<details><summary>Solution</summary>7.5°. After a quarter of an hour, the hour hand is 7.5° past the 3.</details>

**L9.** How many times a day do the hour and minute hands overlap?
<details><summary>Solution</summary>22 times (every 12/11 hours).</details>

**L10.** How many trailing zeros does 100! have?
<details><summary>Solution</summary>24. ⌊100/5⌋ + ⌊100/25⌋ = 20 + 4.</details>

**L11.** Four people have to cross a bridge at night (1, 2, 5, 10 minutes), at most two at a time, with one flashlight. Minimum time?
<details><summary>Solution</summary>17 minutes: 1+2 across (2), 1 back (1), 5+10 across (10), 2 back (2), 1+2 across (2).</details>

**L12.** 1000 bottles of wine, one is poisoned. Test strips show the poison after 24 h. How many strips do you need to find the bottle within 24 h?
<details><summary>Solution</summary>10. Number the bottles in binary. Strip k gets a drop from every bottle whose k-th bit is set. The pattern of discolored strips is the binary number of the bottle.</details>

**L13.** A chessboard with two opposite corner squares removed: can it be covered with 31 dominoes (2 squares each)?
<details><summary>Solution</summary>No. Both removed squares have the same color, but every domino covers one black and one white square.</details>

**L14.** A rope lies taut around the equator. You lengthen it by 1 m and lift it evenly everywhere. How high?
<details><summary>Solution</summary>1/(2π) m ≈ 16 cm, independent of the Earth's radius!</details>

**L15.** The sum of all digits of the numbers from 1 to 100?
<details><summary>Solution</summary>901. From 1 to 99, every digit 0–9 appears 10 times in the units place and 10 times in the tens place: 2 · 10 · 45 = 900. Add the 1 from 100.</details>

**L16.** 8 balls, one is heavier. What is the minimum number of weighings on a balance scale?
<details><summary>Solution</summary>2. 3 against 3: if they balance, it is among the remaining 2, otherwise among the heavier 3. One more weighing finds it.</details>

**L17.** With a 3-liter and a 5-liter jug: how do you measure exactly 4 liters?
<details><summary>Solution</summary>Fill the 5, pour into the 3 (2 remain), empty the 3, pour the 2 into the 3, fill the 5, top up the 3 (1 liter flows over) – 4 liters remain in the 5.</details>

**L18.** There are 9 marbles in a row. Two players alternately take 1, 2 or 3. Whoever takes the last one wins. Do you want to go first?
<details><summary>Solution</summary>Yes. Take 1 so that 8 remain (a multiple of 4), and afterwards complement every move of your opponent to 4.</details>

## Fermi Estimates

There is no "right" answer to an estimate; what is evaluated is the **approach**:
1. Break the problem down into factors (top-down *and* bottom-up)
2. Pick a round, justified number for every factor
3. State the result with its order of magnitude, plus a plausibility check via a second approach
4. State your uncertainty: "a factor of 3 up or down"

**Practice questions** (write down your approach, then look up the answer):

1. How many piano tuners are there in Chicago?
2. How many tennis balls fit into an airplane (A320)?
3. How many liters of beer are drunk during Oktoberfest?
4. How many shares are traded on the NYSE on a single trading day (number of shares and dollar volume)?
5. How much storage do all trades and quotes of the US equity markets need for one day?
6. How many messages per second does a feed handler for the entire US options market have to process at peak times?
7. How many gas stations are there in the United States?
8. How long would it take you to count a billion dollars in $1 coins?
9. How many Google searches are there per second worldwide?
10. What is the annual revenue of a single food truck?

> 💡 Questions 5 and 6 come up in similar form in HFT interviews. They combine estimation with systems knowledge
> (message size, bandwidth, storage), see [cs/03_systems](../../basics/cs/03_systems/README.md).

## Resources

- *Heard on the Street* (Timothy Crack), the brainteaser chapter
- *How Would You Move Mount Fuji?* (William Poundstone), a classic on logic questions
- *Guesstimation* (Weinstein & Adam), Fermi training
- [Jane Street Puzzles](https://www.janestreet.com/puzzles/archive/)
