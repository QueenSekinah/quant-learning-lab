# 📈 Market Making & Trading Games

> Trading firms don't test whether you have finance knowledge, but whether you **think like a trader**: estimate quickly, quantify
> uncertainty, make prices, react to information, limit risk and admit mistakes. Typical are "make me a market" questions
> and games with cards/dice, often with the interviewer as your counterparty.

---

## 🎓 The Basics

**"Make me a market on X"** means: name a **bid** (the price at which you buy) and an **ask** (the price at which you sell),
optionally with a size. Example: "I'm 40 at 50, 10 lots."

| Principle | Meaning |
|---|---|
| **Fair value in the middle** | Your mid should be your best estimate of the expected value |
| **Width = uncertainty** | Little idea means a wide market. But too wide is useless – interviewers want tight, bold markets with a rationale |
| **Adverse selection** | Whoever trades with you may know more. After every trade ask: *what does this tell me?* |
| **Update after trades** | If the counterparty buys at 50, the value is probably > 50. Move your market up |
| **Inventory skew** | If you are long, lower both prices a little to sell (and stop buying) |
| **Size = conviction** | Trade bigger with high confidence, smaller with uncertainty |
| **Edge first** | Only trade if your expected profit is positive. "I'm indifferent" is no reason to trade |
| **Admit mistakes** | "I was wrong, I'm moving my fair value to …" is a strength |

## 🎲 Practice Formats

### 1. Estimation markets (alone or in pairs)
Make a market (e.g. a 90 % confidence interval as the spread) and check afterwards:
- Number of UN member states · height of Mount Everest in m · population of New York City · great-circle distance London–New York in km
- Founding year of the New York Stock Exchange · number of bones in the human body · length of the Nile in km
- Number of stocks in the S&P 500 (careful!) · Apple's market cap in trillions of $ · number of EU member states

**Calibration test:** give 90 % intervals for 20 such questions. Do about 18 answers fall inside? Most people are
**overconfident** (only 10–12 hits). Repeat the test monthly – calibration can be trained.

### 2. Dice and card markets (in pairs)
- **Sum of 3 dice:** make a market (fair is 10.5). Then one die is revealed (e.g. a 6): the new fair value is 13. And so on.
- **Sum of hidden cards:** every player gets one card (1–13). A contract on the sum of all cards is traded. Everyone only knows their own card.
  Good traders use their own information *and* the information from the other players' trades.
- **Maximum of 5 rolls**, **number of heads in 10 tosses**, with options on them (e.g. a call with strike 6).

### 3. Figgie
A card game by Jane Street for training trading intuition: [figgie.com](https://www.figgie.com/). Play it online or with friends.

### 4. Competitions
- **IMC Prosperity** (an annual trading challenge with Python algorithms and manual rounds)
- **Optiver** and **Jane Street** events at universities (e.g. the Estimathon, trading game nights)
- Watch for announcements on the career pages and at your university.

## 🧪 Programming Exercise: Your Own Trading Game Simulator

Create `interview/04_market_making/game.py`:
1. A **dice-sum market** against a bot: you enter a bid/ask, the bot knows k of the 3 dice and trades rationally
   (buys if its conditional expectation > ask, sells if < bid).
2. Log PnL, inventory and your spread over 100 rounds.
3. Extend the bot population with *uninformed* traders (who trade randomly). From which share of informed bots on does which spread pay off?
   [P08](../../projects/P08_market_making_sim/README.md) takes this bridge to theory (Glosten-Milgrom) further.

## 🎯 Typical Interview Questions

1. Make me a market on the number of piano tuners in Chicago.
2. Make me a market on the sum of two dice. Now I tell you that one die shows a 5. New market? I buy at your ask. What do you think now?
3. Let's play: I draw a card, you make a market on its value (ace = 1 … king = 13). I may trade. How wide do you quote, and why?
4. You are long 10 contracts and the market drops. What do you do?
5. Which game would you rather play: $1M for sure or a 50 % chance at $3M? And as a firm with $10B of capital?
6. How would you price a bet that it rains tomorrow?

## 📚 Resources

- *Trading and Exchanges* (Larry Harris), the chapters on dealers and market makers
- *The Logic of Sports Betting* (Miller & Davidow), probabilities, markets and edge
- *Thinking in Bets* (Annie Duke), decisions under uncertainty (a former poker pro)
- *Superforecasting* (Tetlock & Gardner), calibration and estimation
- Poker: understand pot odds, expected value and variance. SIG, for example, famously uses poker in its training.
