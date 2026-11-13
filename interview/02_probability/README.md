# 🎲 Probability & Expected Value – 53 Interview Problems

> The heart of every quant interview. **Rules for training:**
> 1. First try it yourself for 5–10 minutes, **out loud** and on paper.
> 2. Write down your answer with its reasoning, *then* expand the solution.
> 3. If your answer was wrong: note *which trick was missing* (linearity? first step? symmetry?) and repeat the problem a week later.
> 4. Where possible, check answers by simulation (tools from [math/03](../../basics/math/03_probability/README.md)).
>
> Progress: tick off solved problems in your [journal](../../journal/README.md). Goal: be able to solve all 53 **without** looking at the solutions.

---

## A. Dice & Coins

**A1.** How many times do you have to roll a fair die on average until a 6 appears?
<details><summary>Solution</summary>6. Geometric distribution with p = 1/6, E = 1/p.</details>

**A2.** How many rolls on average until every face has appeared at least once?
<details><summary>Solution</summary>6·(1 + 1/2 + … + 1/6) = 14.7 (coupon collector: a sum of geometric waiting times 6/6 + 6/5 + … + 6/1).</details>

**A3.** Expected value of the maximum of two dice?
<details><summary>Solution</summary>161/36 ≈ 4.47. P(max ≤ k) = (k/6)², so P(max = k) = (2k − 1)/36 and E = Σ k(2k−1)/36.</details>

**A4.** Expected value of the absolute difference of two dice?
<details><summary>Solution</summary>70/36 = 35/18 ≈ 1.94. Frequencies of |d| = 0…5: 6, 10, 8, 6, 4, 2.</details>

**A5.** You roll a die and receive the face value in dollars. You may re-roll **once** (then the second roll counts). Fair price of the game?
<details><summary>Solution</summary>$4.25. Re-roll on 1–3 (the expected value of a re-roll is 3.5). E = (4 + 5 + 6)/6 + (3/6) · 3.5 = 2.5 + 1.75.</details>

**A6.** As A5, but with up to **three** rolls?
<details><summary>Solution</summary>14/3 ≈ 4.67. With two rolls left the game is worth 4.25, so on the first roll keep only a 5 or 6: (5 + 6)/6 + (4/6) · 4.25.</details>

**A7.** Which is more likely: at least one 6 in 4 rolls, or at least one double 6 in 24 rolls of two dice?
<details><summary>Solution</summary>The first: 1 − (5/6)⁴ ≈ 0.518 vs. 1 − (35/36)²⁴ ≈ 0.491 (Chevalier de Méré).</details>

**A8.** Expected number of coin tosses until "HH"? Until "HT"?
<details><summary>Solution</summary>6 and 4. First-step analysis: after an H, a T sends you back to the start for "HH", but finishes "HT" – and for "HT" a further H keeps your progress.</details>

**A9.** Expected tosses until both sides (H and T) have appeared at least once?
<details><summary>Solution</summary>3. The first toss is arbitrary; after that you wait geometrically with p = 1/2 for the other side: 1 + 2.</details>

**A10.** Expected tosses until "HHH"?
<details><summary>Solution</summary>14. In general 2^(n+1) − 2 for n heads in a row.</details>

**A11.** Penney's game: player A picks "HHT", player B "THH". The coin is tossed until one of the patterns appears. B's probability of winning?
<details><summary>Solution</summary>3/4. HHT only wins if the first two tosses are HH (1/4). Otherwise a T appears before the first HH, and THH is guaranteed to come first.</details>

**A12.** Expected number of *distinct* faces in 6 rolls?
<details><summary>Solution</summary>6 · (1 − (5/6)⁶) ≈ 3.99. One indicator per face plus linearity of expectation.</details>

**A13.** Probability that the sum of two dice is a prime?
<details><summary>Solution</summary>15/36 = 5/12. Sums 2, 3, 5, 7, 11 with 1 + 2 + 4 + 6 + 2 combinations.</details>

**A14.** Expected rolls until two *consecutive* rolls are equal?
<details><summary>Solution</summary>7. After the first roll, every further roll equals the previous one with p = 1/6, so 1 + 6.</details>

**A15.** You roll a die until a 6 appears. Given that **all** rolls were even, how many rolls do you expect?
<details><summary>Solution</summary>1.5 (not 3!). The condition "only even numbers before the first 6" is equivalent to only looking at rolls that avoid 1, 3 and 5, i.e. "wait for the first result from {1, 3, 5, 6}" – and that result must be a 6. The waiting time for {1, 3, 5, 6} is geometric with p = 2/3, so 1.5. A notorious trap.</details>

## B. Conditional Probability & Bayes

**B1.** A family has two children, at least one of them is a boy. Probability of two boys? And if the **older** one is a boy?
<details><summary>Solution</summary>1/3 and 1/2. In the first case BB, BG, GB remain.</details>

**B2.** As B1, but: "At least one is a girl born on a Tuesday." P(two girls)?
<details><summary>Solution</summary>13/27. Of the 196 equally likely (sex, weekday) pairs, 27 satisfy the condition, 13 of them with two girls.</details>

**B3.** A disease has 1 % prevalence. The test detects 99 % of the sick and gives a false alarm for 5 % of the healthy. The test is positive. P(sick)?
<details><summary>Solution</summary>≈ 16.7 %. 0.0099 / (0.0099 + 0.0495) = 1/6. The low base rate dominates.</details>

**B4.** Monty Hall: you pick door 1, the host (who knows where the car is) opens a goat door. Switch?
<details><summary>Solution</summary>Yes. Switching wins with 2/3 – exactly when the first choice was wrong.</details>

**B5.** Three boxes: gold/gold, silver/silver, gold/silver. You draw a random coin from a random box: gold. P(the other coin is gold too)?
<details><summary>Solution</summary>2/3. Of the three gold coins, two are in the GG box (Bertrand's box).</details>

**B6.** Among 1000 coins, one has two heads. You draw one at random and toss it 10 times: 10 heads. P(trick coin)?
<details><summary>Solution</summary>1024/2023 ≈ 0.506. Prior ratio 1 : 999, likelihood ratio 1024 : 1.</details>

**B7.** Russian roulette: a revolver with 6 chambers, 2 *adjacent* bullets, the cylinder is spun. Your opponent pulls the trigger and survives. You may spin again or pull the trigger directly. What do you do?
<details><summary>Solution</summary>Don't spin: you survive with 3/4 (of the 4 empty chambers, 3 lead to another empty one). With a spin it is 4/6 = 2/3.</details>

**B8.** Two-envelope paradox: one envelope contains twice as much money as the other. You open one and see $100. "With 50 % the other one holds $200, otherwise $50, so the expectation is $125 – switch!" Where is the mistake?
<details><summary>Solution</summary>The assumption "50/50 for every observed amount" requires an (impossible) uniform distribution over all amounts. With any real prior distribution, the switching decision depends on the observed amount. Without information, switching is neutral on average.</details>

**B9.** Two players take turns tossing a coin; whoever tosses heads first wins. P(the player who starts wins)?
<details><summary>Solution</summary>2/3. p = 1/2 + (1/4)p, so p = 2/3.</details>

## C. Linearity of Expectation

**C1.** n people throw their hats into a box and draw at random. Expected number who get their own hat? P(nobody) for large n?
<details><summary>Solution</summary>1 (n indicators with 1/n each). P(nobody) → 1/e ≈ 0.368 (derangements).</details>

**C2.** Expected number of "runs" (maximal blocks of equal sides) in n coin tosses?
<details><summary>Solution</summary>(n + 1)/2. A run starts at toss 1 for sure and at every further toss with p = 1/2.</details>

**C3.** Expected number of pairs of people sharing a birthday among n people?
<details><summary>Solution</summary>C(n, 2)/365. For n = 28 this is already > 1.</details>

**C4.** You draw cards from a shuffled 52-card deck. Expected number of cards drawn up to and including the first ace?
<details><summary>Solution</summary>53/5 = 10.6. The 4 aces split the 48 other cards into 5 gaps of equal expected size (9.6 on average), plus the ace itself.</details>

**C5.** Expected number of local maxima in a random permutation of 1…n (boundary positions count if they are larger than their single neighbor)?
<details><summary>Solution</summary>(n + 1)/3. Interior position: 1/3, boundary: 1/2, so (n − 2)/3 + 1.</details>

**C6.** A frog sits at 0 and wants to reach n. Every jump lands uniformly on one of the remaining positions 1…(remaining distance) ahead. Expected number of jumps?
<details><summary>Solution</summary>H_n = 1 + 1/2 + … + 1/n (for n = 10: ≈ 2.93). Each position k is visited with probability 1/(n − k + 1).</details>

## D. Continuous & Geometric Probability

**D1.** A stick of length 1 is broken at two uniformly random points. P(the three pieces form a triangle)?
<details><summary>Solution</summary>1/4. Condition: no piece is ≥ 1/2. That is the middle triangle in the unit-square picture.</details>

**D2.** Expected distance between two independent U(0,1) points?
<details><summary>Solution</summary>1/3.</details>

**D3.** Expected value of the minimum and of the maximum of n independent U(0,1)?
<details><summary>Solution</summary>1/(n + 1) and n/(n + 1). The n points cut [0, 1] into n + 1 pieces of equal expected length.</details>

**D4.** Three random points on a circle. P(the triangle contains the center)?
<details><summary>Solution</summary>1/4. Complement: all three lie in a semicircle, P = 3/4 (in general n/2^(n−1)).</details>

**D5.** Two people arrive uniformly between 12:00 and 13:00 and each waits 15 minutes. P(they meet)?
<details><summary>Solution</summary>7/16. 1 − (45/60)².</details>

**D6.** You draw U(0,1) numbers until their sum exceeds 1. Expected number of draws?
<details><summary>Solution</summary>e ≈ 2.718. P(sum of n numbers < 1) = 1/n!, and E[N] = Σ P(N > n) = Σ 1/n! = e.</details>

**D7.** X, Y, Z independent, continuous, identically distributed. P(X > Y > Z)?
<details><summary>Solution</summary>1/6. Symmetry: all 3! orderings are equally likely.</details>

**D8.** E[max(X, Y)] for independent X, Y ~ U(0,1)? And E[X | X > Y]?
<details><summary>Solution</summary>2/3 for both. It is the same quantity: conditional on X > Y, X is the maximum.</details>

**D9.** A bus comes every 10 minutes on average (Poisson process). You arrive at a random time. Expected waiting time? Expected length of the gap you land in?
<details><summary>Solution</summary>10 minutes (memorylessness) and 20 minutes (the inspection paradox: you "catch" long gaps more often).</details>

## E. Random Walks, Markov Chains & Stopping

**E1.** Gambler's ruin: you have $30, play a fair game for $1 per round and stop at $0 or $100. P(you reach 100)? Expected duration of the game?
<details><summary>Solution</summary>0.3 and 30 · 70 = 2100 rounds. A martingale argument, or the recursion E_i = 1 + (E_{i−1} + E_{i+1})/2.</details>

**E2.** A symmetric random walk starting at 0 stops at +n or −n. Expected number of steps?
<details><summary>Solution</summary>n². Follows from E1 with i = n and N = 2n.</details>

**E3.** 100 passengers, 100 seats. The first one sits down at random; everyone after takes their own seat if it is free, otherwise a random one. P(the last passenger gets their own seat)?
<details><summary>Solution</summary>1/2. All that matters is whether seat 1 or seat 100 is taken first, and the two are symmetric.</details>

**E4.** An ant walks along the vertices of a cube and picks every edge with equal probability. Expected steps until the opposite vertex?
<details><summary>Solution</summary>10. States by distance 3 → 2 → 1 → 0: E₃ = 1 + E₂, E₂ = 1 + (2/3)E₁ + (1/3)E₃, E₁ = 1 + (2/3)E₂, so E₂ = 9 and E₃ = 10.</details>

**E5.** Secretary problem: n applicants in random order, you must accept or reject each immediately. Strategy to hire the best one with maximum probability?
<details><summary>Solution</summary>Reject the first n/e, then take the first one who is better than everyone so far. Probability of success → 1/e ≈ 37 %.</details>

**E6.** St. Petersburg: toss a coin until the first head. If heads comes on toss n, you win $2ⁿ. How much would you pay to play?
<details><summary>Solution</summary>The expected value is infinite, but only a small amount is reasonable. Discuss: the bank's finite wealth, utility functions (log), Kelly. With log utility and $1000 of wealth it is only about $10. In the interview the *discussion* counts, not a number.</details>

## F. Trading-Style Expected-Value Questions

**F1.** A bet pays even money (odds 1:1: win your stake with 60 %, otherwise lose it). What fraction of your wealth do you bet per round?
<details><summary>Solution</summary>Kelly: f* = p − q/b = 0.6 − 0.4 = 20 %. Expected log growth ≈ 2 % per round. Double Kelly (40 %) has *negative* typical growth.</details>

**F2.** I draw a number X ~ U(0, 100). You may submit a bid b. If b ≥ X, you buy at b and I then pay you 1.5·X. Optimal bid?
<details><summary>Solution</summary>Profit if your bid wins: 1.5X − b with X ~ U(0, b), so E = b/100 · (0.75b − b) < 0. Bid nothing (b = 0) – every win is a loss on average (winner's curse / adverse selection!).</details>

**F3.** A die is rolled, and you don't see the result. I offer to sell you the result in dollars for $3.60 or buy it from you for $3.40. Is that fair? What if I know the result?
<details><summary>Solution</summary>Fair is 3.5. My market 3.40 / 3.60 is centered on the expectation, so it is profitable for neither of us. If I know the result, I only trade when it hurts you (adverse selection) – then you should not trade at all, or widen the spread massively.</details>

**F4.** A stock is at 100 and tomorrow moves to 110 with 50 %, otherwise to 90. What is the fair price of a call with strike 100 (zero interest)? How do you hedge it?
<details><summary>Solution</summary>5. Replication: Δ = (10 − 0)/(110 − 90) = 0.5 shares, borrow 45 → value 0.5 · 100 − 45 = 5. The risk-neutral probability happens to be 1/2 here.</details>

**F5.** Two independent strategies, each with Sharpe 1. Sharpe of the combination weighted for equal risk?
<details><summary>Solution</summary>√2 ≈ 1.41. With correlation ρ: 2/√(2 + 2ρ).</details>

**F6.** You get $1 per pip rolled, but may stop after every roll. If a 6 comes up, you lose everything and the game ends. When do you stop?
<details><summary>Solution</summary>When your total s is ≥ 15. Another roll adds (1/6)(1 + … + 5) = 2.5 on average and costs your total s with probability 1/6. It pays off as long as 2.5 > s/6, i.e. s < 15.</details>

**F7.** You have to guess the number I *am thinking of* (1–100) and after every guess you hear "higher/lower". I pay 100 − 10·(number of guesses). What is the most you would pay to play if I pick the number at random? And if I play against you?
<details><summary>Solution</summary>Binary search needs at most 7 guesses, ≈ 5.8 on average for a uniform choice, so the game is worth ≈ $42. If the opponent chooses adversarially, plan for the worst case (7 guesses → $30), or use a *randomized* search strategy. A good discussion about game theory.</details>

**F8.** A market maker quotes 99/101 for an asset with fair value 100. 80 % of counterparties are uninformed; 20 % know whether the value is about to jump to 95 or 105. Does the market maker make money?
<details><summary>Solution</summary>+1 per uninformed trade (half the spread). −4 per informed trade (selling at 101 when the value is 105, or buying at 99 when it is 95). Expectation 0.8 · 1 − 0.2 · 4 = 0. It earns nothing – the spread is exactly break-even. More informed flow forces a wider spread (Glosten-Milgrom).</details>

---

### 📚 More Problems

- *A Practical Guide to Quantitative Finance Interviews* (Xinfeng Zhou), chapters 2 and 4
- *Fifty Challenging Problems in Probability* (Mosteller)
- *Heard on the Street* (Timothy Crack)
- [brainstellar.com](https://brainstellar.com/), an online collection with difficulty levels
- [Jane Street Puzzles](https://www.janestreet.com/puzzles/), one (hard) puzzle every month
