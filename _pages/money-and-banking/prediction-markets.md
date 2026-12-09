---
title: "Chapter 12: Prediction Markets"
permalink: /money-and-banking/prediction-markets/
---

{% include money-and-banking/toc %}

Prediction markets let people trade on whether something will happen: who wins an election, whether the Fed raises rates, whether it rains on Saturday. Platforms like Kalshi and Polymarket have grown quickly, and they bring together nearly every idea from this course. Contracts are priced with supply and demand, they work like bonds, they raise the same efficiency questions as the stock market, and the forecasts they produce are a **public good**.

## Basics

An **Event Contract** is a contract that pays $1 if the stated event happens and $0 if it doesn't. It is similar to a zero coupon bond from Chapter 8. There are no coupon payments, it makes one payment of $0 or $1 at maturity, and its price is set by supply and demand.

Consider a contract on which party wins the next presidential election. Suppose you buy 200 Democratic party (Yes) contracts for $116. If a Democrat wins, you get $200, a profit of $84. Otherwise, you get $0 and lose your $116.

The price also tells us what the market thinks will happen. **Implied Probability** is the probability of an outcome that is embedded in the price of the contract. It is simply the price. If Democratic party (Yes) sells for $0.58, the market implies the Democratic party has a 58% chance of winning.

The platform (Kalshi or Polymarket) never sells contracts itself. It is a middleman running two markets.

1. **Primary market**: the platform matches someone who wants to buy Yes with someone who wants to buy No. Contracts are created and sold in pairs, so for every Yes there is a No. The platform holds the money until the event resolves, then pays $1 per correct contract.
2. **Secondary market**: the platform matches someone who wants to buy Yes with someone who wants to sell Yes. No new contracts are created. Anyone holding a contract can sell it at any moment, which lets them "cash out" whenever they want.

### Is This Legal?

As of 2027, prediction markets are available in almost every state, even where sports betting and online betting are not legal. The platform matches traders rather than betting against them, so there is no house like in a casino.

Platforms argue their contracts are **Derivatives**, specifically swaps. Derivatives are contracts whose value comes from something else, such as an asset, a price, or an event. Examples include futures, options, and swaps. Here, the value comes from whether an event occurs. Derivatives fall under federal law rather than state law. They are regulated by the Commodity Futures Trading Commission (CFTC) and must be traded on a Designated Contract Market, which Kalshi and Polymarket's US branch are.

Many states argue that sports contracts are gambling. After all, there is no real difference between betting on Georgia to win and buying a contract that pays if Georgia wins. The CFTC can block any contract having to do with terrorism, war, gaming, or illegal activity if it is contrary to the public interest, and many states claim sports contracts are gaming. It has been largely resolved that elections are not games, so election contracts are legal.

The courts have disagreed. As of 2027, the federal appeals court covering New Jersey had ruled that the contracts are derivatives, implying they are legal federally, while the federal appeals court covering Nevada had ruled that they are sports gambling, implying it is up to the states to regulate them. A split like this is the kind of question the Supreme Court may ultimately settle.

Compare this to traditional sports betting, either in person at a casino or through a sportsbook app. As of 2027, 39 states and Washington, DC allowed some form of it. Of those, 28 states and DC allowed both in-person and online betting, 8 states allowed in-person betting only, and 3 allowed online betting only. The other 11 states did not allow it at all.

<figure class="map"><img src="/images/money-and-banking/prediction-markets/ch-sports-betting-map.svg" alt="Map of legal sports betting by state as of 2027. Both in-person and online betting were legal in 28 states and Washington, DC. In-person betting only was legal in 8 states: Mississippi, Montana, Nebraska, New Mexico, North Dakota, South Dakota, Washington, and Wisconsin. Online betting only was legal in 3 states: Tennessee, Vermont, and Wyoming. Sports betting was not legal in 11 states: Alabama, Alaska, California, Georgia, Hawaii, Idaho, Minnesota, Oklahoma, South Carolina, Texas, and Utah."></figure>

### Event Contracts vs Other Assets

It helps to compare a derivative to the asset underneath it.

| <span class="visually-hidden">Feature</span> | Underlying Asset | Derivative |
|:---|:---|:---|
| What you buy | A share of an S&P 500 index fund | A contract that pays $1 if the S&P 500 closes above 7,800 on Friday |
| What you own | A small piece of 500 companies | A claim to $1 if the event happens |
| Underlying asset | Itself | The S&P 500 |
| Value comes from | The 500 companies' future profits | The level of the S&P 500 |
| If the S&P 500 rises | You gain | The contract is more likely to pay, so its price rises |
| Regulated by | SEC | CFTC |

Event contracts are also related to **futures contracts**, which we will see again when we talk about **hedging**.

| <span class="visually-hidden">Feature</span> | Underlying Asset | Futures Contract | Event Contract |
|:---|:---|:---|:---|
| What you buy | A bushel of corn | An agreement to buy 5,000 bushels of corn at $4.40 per bushel on December 1 | A contract that pays $1 if corn is above $4.40 per bushel on December 1 |
| What you own | Physical corn | An obligation to buy corn at $4.40 | A claim to $1 if the event happens |
| Underlying asset | Itself | Corn | Corn |
| Value comes from | Supply and demand for corn | The price of corn | The price of corn |
| If corn's price rises | You gain | You gain on every bushel | The contract is more likely to pay, so its price rises |
| Regulated by | Not a financial product | CFTC | CFTC |

Finally, compare a contract to a regular sports bet.

| <span class="visually-hidden">Feature</span> | Sportsbook Bet | Kalshi Contract |
|:---|:---|:---|
| What you buy | A $140 bet to win $60 on the Braves | 200 Braves (Yes) contracts at $0.70 ($140) |
| What you own | A claim against the sportsbook | A claim to $1 per contract if the Braves win |
| Underlying asset | None | None |
| Value comes from | The game | The game |
| If the Braves take the lead | Only the sportsbook's cash out offer changes | The contract is more likely to pay, so its price rises |
| Regulated by | State gaming commission | CFTC (disputed) |

### How Platforms Make Money

Platforms hold the money until a contract resolves, and they never take a portion of the winnings. Instead, they charge a fee when a trade occurs. The fee is charged when a contract is bought and when it is sold, including on the secondary market, but not when it settles. Kalshi's fee is below, and Polymarket's is structured similarly.

$$
\text{Kalshi's Fee} = 0.07 \times \text{Number of Contracts} \times \text{Price} \times (1 - \text{Price})
$$

On the $116 purchase of 200 Democratic party (Yes) contracts, the fee is

$$
\text{Kalshi's Fee} = 0.07 \times 200 \times 0.58 \times (1 - 0.58) = \$3.4104 \approx \$3.42
$$

Kalshi always rounds up. Fees are highest on contracts priced near $0.50 and fall as the price nears $0 or $1. Since platforms earn their money on every trade, they don't care who wins. What they want is trading volume.

## Pricing Contracts

Why would anyone buy or sell a contract? Because they believe the actual probability differs from the implied probability. Let $$p$$ be the price (the implied probability) and $$q$$ be your belief that the event happens.

- If $$p < q$$, you think the event is more likely than the market does. Buy Yes contracts or sell No contracts.

$$
E[\text{Profit of buying Yes}] = q \times \$1 - p = q - p > \$0
$$

- If $$p > q$$, you think the event is less likely than the market does. Buy No contracts or sell Yes contracts.

$$
E[\text{Profit of selling Yes}] = p - q > \$0
$$

Suppose a contract on the Fed raising interest rates is priced at $0.45, and you believe there is a 55% chance the Fed raises rates. Your expected profit on 400 contracts is

$$
\begin{aligned}
E[\text{Profit per contract}] &= 0.55 \times \$1 - 0.45 = \$0.10 \\
E[\text{Profit on 400 contracts}] &= \$0.10 \times 400 = \$40
\end{aligned}
$$

The gap between $$p$$ and $$q$$ must be big enough that you still profit after the fee.

$$
\begin{aligned}
\text{Kalshi's Fee} &= 0.07 \times 400 \times 0.45 \times (1 - 0.45) = \$6.93 \\
E[\text{Profit, net of fees}] &= \$40 - \$6.93 = \$33.07
\end{aligned}
$$

Now suppose a Yes contract on "Will the economy enter a recession this year?" trades at $0.30, and you think there is only an 18% chance of a recession. Since $$q = 0.18 < p = 0.30$$, you think a recession is less likely than the market does, so you sell Yes contracts. Ignoring fees, selling 500 of them gives

$$
\begin{aligned}
E[\text{Profit of selling Yes}] &= p - q = 0.30 - 0.18 = \$0.12 \text{ per contract} \\
E[\text{Profit of selling 500}] &= \$0.12 \times 500 = \$60
\end{aligned}
$$

Remember, when you buy Yes, someone else is either buying No or selling Yes. Just like in the stock market, someone always takes the other side of your trade. We are also assuming traders are risk neutral. Risk averse traders need a larger gap between $$p$$ and $$q$$ before they are willing to trade.

### The Market for a Contract

We can now draw the market for any Yes contract.

- **Demand** is the traders who think $$q > p$$. The lower the price, the better the deal they think they are getting, and the more they want.
- **Supply** is the traders who think $$q < p$$. The higher the price, the better the deal they think they are getting, and the more they want to sell.

The price can never go above $1 or below $0. The most a contract can pay is $1, so no one will ever pay more than that, and the least it can pay is $0, so no one will ever sell it for less.

<figure><img src="/images/money-and-banking/prediction-markets/ch-market.svg" alt="Contract market. Supply and demand cross at the price p star and quantity Q star. The vertical axis is the price, which is also the implied probability, and runs from $0, or 0%, to $1, or 100%."></figure>

Equilibrium is where the money betting the price is too low equals the money betting the price is too high. That equilibrium price is the implied probability: the market's consensus belief that the event will occur, weighted by money.

## Why Price Equals Implied Probability

Suppose inflation is suddenly believed to be high. The Fed may want to raise interest rates to decrease the money supply and slow inflation. Consider the market for "Will the Fed raise interest rates at its next meeting?"

- More traders now think the contract is underpriced ($$q > p$$, so $$E[\text{Profit}] > 0$$). More people want to buy Yes or sell No, so demand increases.
- Fewer traders think the contract is overpriced ($$q < p$$). Fewer people want to sell Yes or buy No, so supply decreases.

<figure><img src="/images/money-and-banking/prediction-markets/ch-price-up.svg" alt="Contract market where demand shifts right to D prime and supply shifts left to S prime. The price rises from p star to p prime while the quantity stays at Q star."></figure>

The price increases, matching the change in people's belief that the event will occur. The new price $$p'$$ is where the same amount of money bets the contract is undervalued as overvalued. The change in quantity is ambiguous due to the law of concurrent shifts.

Now consider the same contract, but new data shows the unemployment rate increased last month. The Fed is now likely to engage in expansionary monetary policy: increasing the money supply and lowering the federal funds rate, which lowers all interest rates.

- Fewer traders think the contract is underpriced, so fewer people want to buy Yes. Demand decreases.
- More traders think the contract is overpriced, so more people want to sell Yes. Supply increases.

<figure><img src="/images/money-and-banking/prediction-markets/ch-price-down.svg" alt="Contract market where demand shifts left to D prime and supply shifts right to S prime. The price falls from p star to p prime while the quantity stays at Q star."></figure>

The price decreases to match the new beliefs, and again the change in quantity is ambiguous.

Here is one more. Consider Yes contracts on "Will a major regional bank fail this year?" One afternoon, a regional bank announces large losses on its bond holdings, and its depositors begin withdrawing their money. A bank run makes it more likely the bank fails, so traders believe a failure is more likely ($$q$$ increases). More traders think the contract is underpriced, so demand increases, and fewer think it is overpriced, so supply decreases. Just like the first graph above, the price and implied probability increase, and the change in quantity is ambiguous.

### First Movers and Market Makers

First movers make the largest profit. The biggest expected profit exists right after news comes out, before the price adjusts, so those who act on new information before anyone else earn the most. But prediction markets are a zero-sum game (before fees), so who loses to the first movers?

**Market Makers** are traders who always post prices to buy (the bid price) and sell (the ask price). They earn the spread between the two prices, which can be as small as $0.01, and they don't care about the outcome. Market makers face a problem of **Asymmetric Information**: when one side of a deal or transaction knows more than the other side. In particular, they face **Adverse Selection**: when one side of a transaction has more or better information than the other and selects into the market, hurting the less informed side. Market makers set their prices at some point in time. When new information changes people's beliefs, traders immediately buy or sell at the market makers' old prices with their updated beliefs.

Consider a market on "Will interest rates increase?" around the time of a CPI report. Market makers are willing to buy Yes at $0.52 and sell Yes at $0.53, earning $0.01 for each pair of trades. The implied probability is about a 52% chance that rates increase. Then the report says inflation is higher than expected, and people now think there is a 70% chance rates increase. Professionals act immediately while the prices are still $0.52 and $0.53. They buy Yes at $0.53, since they now believe it is worth $0.70, and no one sells Yes for $0.52. The market makers lose to everyone who acts on the new information before they update their prices.

## Resolution of Contracts

**Resolution Rules** are the written terms, set before trading begins, that determine how a contract resolves. They include:

- **Resolution source**: where the outcome comes from.
- **End date**: when the contract can resolve.
- **Edge cases**: what happens in unusual situations.

The title describes the question, but the rules are the contract. Take "Will the Fed raise interest rates at its December meeting?" The source is the FOMC statement on the Federal Reserve's website, and the contract resolves Yes if the FOMC raises its federal funds rate target. But what if the Fed raises rates at an emergency meeting in November instead? The rules must say how this case resolves before trading begins.

### Resolution Risk

**Resolution Risk** is the risk that a contract resolves differently from what actually happened, causing it to pay out incorrectly. Most resolutions are straightforward: who wins a game or an election, whether a major event happens on or before a certain day, or whether an asset reaches a certain price. Others are much harder.

- **Will it be above X degrees in NYC today?** It can be different temperatures in different parts of the city.
- **Will there be a ceasefire?** What counts as a ceasefire? What if it is broken the following day?
- **Will the Chair of the Fed say "recession" at their next press conference?** Does "recessionary" count?
- **Will the unemployment rate be above 4.5% on this date?** The BLS issues initial unemployment numbers, then revises them as more data becomes available.
- **What if the person the contract is about dies before the end date?** Should the contract be void, or paid as if the event didn't happen?
- **Will X wear a suit before July?** What counts as a suit? A contract like this on Ukrainian President Zelensky gathered $237 million in trading volume in 2025. It was originally decided as Yes, then disputed. The suit's designer and many news outlets called it a suit, but the contract resolved No, since an earlier contract on a Zelensky suit had already set the precedent that a suit requires a tie.

Let $$e$$ be the probability that a contract resolves incorrectly. A Yes contract pays $1 if the event happens and resolves correctly, or if the event doesn't happen but resolves incorrectly.

$$
\begin{aligned}
Pr(\text{Event occurs, resolved Yes}) &= q(1 - e) \\
Pr(\text{Event doesn't occur, resolved Yes}) &= (1 - q)e \\
\Rightarrow E[\text{Payoff of Yes}] &= q(1 - e) \times \$1 + (1 - q)e \times \$1
\end{aligned}
$$

Suppose you believe there is an 80% chance the Fed raises the federal funds rate ($$q = 0.80$$). If there is no chance of an incorrect resolution ($$e = 0$$), the expected payoff equals your belief.

$$
E[\text{Payoff of Yes}] = 0.80(1 - 0) \times \$1 + (1 - 0.80)(0) \times \$1 = \$0.80
$$

With a 20% chance of an incorrect resolution,

$$
\begin{aligned}
E[\text{Payoff of Yes}] &= 0.80(1 - 0.20) \times \$1 + (1 - 0.80)(0.20) \times \$1 \\
&= \$0.64 + \$0.04 \\
&= \$0.68 < \$0.80
\end{aligned}
$$

With a 40% chance,

$$
\begin{aligned}
E[\text{Payoff of Yes}] &= 0.80(1 - 0.40) \times \$1 + (1 - 0.80)(0.40) \times \$1 \\
&= \$0.48 + \$0.08 \\
&= \$0.56
\end{aligned}
$$

And with a 50% chance,

$$
\begin{aligned}
E[\text{Payoff of Yes}] &= 0.80(1 - 0.50) \times \$1 + (1 - 0.80)(0.50) \times \$1 \\
&= \$1 \times 0.50 \times (0.80 + 0.20) \\
&= \$0.50
\end{aligned}
$$

As the chance of an error increases, the expected payoff moves away from your belief and toward $0.50. When $$e = 0.50$$, the contract is a coin flip, and your beliefs have no effect on your expected payoff. The price then tells us nothing about the probability of the event. **For the price to equal the implied probability, there must be little chance of error ($$e$$ close to 0).** This is why it is so important for prediction markets to set rules that resolve contracts correctly and credibly.

## Resolution Dispute Protocols

Kalshi and Polymarket each have their own system for disputed resolutions. Kalshi's is centralized: Kalshi settles the market, traders can dispute it, and Kalshi's Outcome Review Committee handles disputed outcomes. Polymarket's is decentralized: the proposed outcome is assumed correct unless someone challenges it, challengers must put up money within 2 hours, and disputes are settled by a vote in which voters with the majority gain money and voters with the minority lose it.

### Kalshi's Centralized Resolution

Each Kalshi contract names its **Source Agencies**, the official sources used to determine the initial outcome, before trading begins. Examples include the Federal Reserve, the Bureau of Labor Statistics, stock market indices, the National Weather Service, Associated Press election race calls, sports leagues like the NFL and NBA, Billboard chart positions, and Rotten Tomatoes movie scores. Kalshi compares the source to the rules and settles the market, and unclear or disputed outcomes go to its Outcome Review Committee.

There are several checks on Kalshi:

- All rules and sources are filed with the CFTC before trading begins, and Kalshi answers to the CFTC if it breaks its own rules.
- Kalshi never takes a side. It has already earned its money through trading, so its profits don't depend on the resolution.
- If Kalshi keeps getting resolutions wrong, people will stop trading on its platform, so it has every incentive to get them right.
- Employees of source agencies are banned from trading contracts settled by their agency.

The weakness is that you must trust one decision maker, and Kalshi has made mistakes. It once listed the San Francisco Unified School District as the source for a 49ers total points market, and only corrected it after a journalist wrote about it.

### Polymarket's Oracle

Polymarket resolves its contracts with an **Oracle**: a system that reports a real-world outcome, which determines the winning (paying) and losing sides of an event contract. Think of the oracle as code that enforces the rules of the resolution process. People supply the answers, and the oracle itself never decides anything. Polymarket uses the Universal Market Access (UMA) Optimistic Oracle, built by Risk Labs, an organization separate from Polymarket. The process has seven steps.

1. **Market creation**: Polymarket writes the resolution rules and submits the question to UMA's Optimistic Oracle.
2. **Proposal**: after the event or end date, a proposer submits the outcome to the oracle with a $750 bond.
3. **Challenge period (2 hours)**: anyone can dispute by posting a matching $750 bond. If no one does, the oracle takes the proposal as the resolution, and the proposer gets their bond back plus a reward. Almost all markets go undisputed.
4. **First dispute**: the oracle throws out the proposal and opens a new proposal round, so the process starts again. The proposer gets their $750 bond back.
5. **Second dispute**: if the new proposal is also disputed, the oracle sends the question to a vote of UMA token holders. UMA is a cryptocurrency that gives you the ability to vote on disputed resolutions.
6. **Debate and voting period (3 to 4 days)**: both sides post evidence publicly. Voters must stake (lock up) their tokens, so they have something to lose and vote for what they believe is correct. They cannot sell or move their tokens until the vote is over. Staking more tokens means risking more and gives you a larger say in the vote. Votes are hidden until everyone has voted, so voters can't coordinate, which makes telling the truth the best strategy. The majority decides the final resolution.
7. **Settlement**: among proposers and disputers, the losing side forfeits its bond, and the winning side gets its bond back plus half of the loser's bond ($375). Among voters, those in the minority and those who didn't vote lose 0.1% of their stake, which is paid to the majority voters. Finally, the winning contract pays $1 and the losing contract pays $0.

Suppose a proposer resolves a contract as Yes, and you are 85% sure the proposal is wrong. The proposal is in its second round, so if you dispute by posting a $750 bond, the question goes to a vote. Assume the voters decide correctly. If you are right, you get your bond back plus $375, and if you are wrong, you lose your $750 bond.

$$
\begin{aligned}
E[\text{Profit of disputing}] &= 0.85 \times \$375 - 0.15 \times \$750 \\
&= \$318.75 - \$112.50 \\
&= \$206.25
\end{aligned}
$$

How sure must you be for disputing to be profitable? Let $$x$$ be the probability you are right.

$$
\begin{aligned}
x \times \$375 &= (1 - x) \times \$750 \\
\$1{,}125x &= \$750 \\
\Rightarrow x &= \tfrac{2}{3}
\end{aligned}
$$

You must be more than about 67% sure. Winning pays half of what losing costs, so only confident traders dispute.

This is how the oracle discourages manipulation at every step:

- **Proposers** risk $750 every time they propose and lose it if their proposal is wrong. False proposals are easy to catch, since anyone can check the source within minutes. Correct proposers get their money back plus a reward.
- **Disputers** earn $375 for disputing a false proposal and lose $750 for disputing a correct one.
- **Voters** gain tokens for voting with the majority and lose tokens for voting with the minority. Since votes are hidden until everyone has voted, no one can copy anyone else, and each voter has to guess how others will vote.

### Manipulation Is Still Possible

The oracle does not make manipulation impossible.

1. **"Ukraine agrees to Trump mineral deal before April?"** Yes jumped from $0.09 to about $1 out of nowhere and resolved Yes, even though no deal was signed. One UMA whale contributed 5 million tokens through 3 accounts, accounting for 25% of all votes, which led to an incorrect, premature resolution. Polymarket called it unprecedented but refused refunds.
2. **UFO files declassification.** On 12/6/25, the price went from $0.05 to $0.90 after someone proposed that some procedural government documents counted as declassification. The $16 million market resolved Yes, even though no documents were released.

There have been a handful of contracts where manipulation was suspected, and as of 2027, Polymarket had never overturned a resolution determined by the oracle, even when it said the result was wrong. In theory, you could still manipulate a market by taking a large position and buying many UMA tokens. UMA's market capitalization was only about $35 million in 2026. However, market manipulation is illegal and subject to CFTC fines and penalties. Like Kalshi, Polymarket has a vested interest in making sure people trust its resolutions, since one scandal could drive people off its platform.

| <span class="visually-hidden">Feature</span> | Kalshi | Polymarket |
|:---|:---|:---|
| Who reports the outcome | Kalshi | An approved proposer, with a $750 bond |
| Who can challenge | Traders ask Kalshi to review | Anyone, with a $750 bond |
| Final say | Outcome Review Committee | Vote of staked UMA token holders |
| Cost of being wrong | CFTC action and lost traders | Lost bond or staked tokens |
| Time to settle | Usually within a day | 2 hours to 6 days |
| You must trust | Kalshi and the CFTC | Incentives |

## Are Prediction Markets Efficient?

Recall the Efficient Market Hypothesis from Chapter 11: prices reflect all available information. Prediction markets are built to satisfy the conditions that make markets efficient. Here is why their prices reflect all available information.

1. **Skin in the game.** Traders lose money when they are wrong, so beliefs are backed by money rather than cheap talk. People aren't trading on hopes or wishes. I am much less likely to bet on the Falcons to win than I am to say the Falcons are going to win.
2. **A first-mover advantage.** News creates a profit opportunity, so professionals trade on it immediately, and the price adjusts within split seconds, just like in the stock market.
3. **Money-weighted beliefs.** The price is where the money betting it's too high equals the money betting it's too low. The price $$p^*$$ is the weighted average of all traders' beliefs $$q_i$$.
4. **Anyone can trade.** A trader anywhere in the world with new or exclusive information can move the price toward the truth. This implies that **insider trading** may actually be beneficial, although it is illegal on CFTC regulated exchanges.
5. **Credible resolutions.** This is the most important one. Without it, the first four wouldn't hold. Traders couldn't profit from being right, so they would have no incentive to "share" their information by trading. With little chance of an incorrect resolution, the price reflects beliefs about the event, not beliefs about the refereeing process.

### What If Prediction Markets Weren't Efficient?

Efficiency implies that $0.20 contracts resolve Yes about 20% of the time, and the same is true for contracts at every price. Suppose instead that $0.20 contracts resolve Yes 25% of the time. People would buy and hold $0.20 contracts, so demand increases and supply decreases. The price of these contracts rises until it reaches $0.25.

<figure><img src="/images/money-and-banking/prediction-markets/ch-inefficient.svg" alt="Contract market where demand shifts right to D prime and supply shifts left to S prime. The price rises from $0.20 to $0.25 while the quantity stays at Q star."></figure>

If prediction markets are efficient, the price is the best available forecast of the event. To beat it, you need information that the market, made up of millions of people, doesn't have. That means information not known to the public, which could mean insider trading.

### The Evidence

Prediction markets do a good job of predicting outcomes. Research finds that prices closely match how often events occur, and prices become more accurate as the end date gets closer, since more public information creates a more accurate forecast. There is also evidence against perfect efficiency.

- **Favorite-Longshot Bias**: the tendency for unlikely outcomes (longshots or underdogs) to be overpriced and likely outcomes (favorites) to be underpriced, common in event contracts and sports gambling. People like to bet on the underdog, which drives its price up, and the opposite happens with the favorite.
- **Bad-times outcomes are slightly overpriced.** Yes contracts on bad events, like high unemployment or high inflation, are overpriced. People tend to believe bad things are much more likely than they are. These contracts may also serve as insurance against bad times. A risk averse person should bet on bad things happening, since the contract pays out when the bad event happens, making it not so bad.
- **Thin Markets**: markets with few trades or participants. Their predictions tend to be less accurate, since a few people can drive the market themselves, which makes it hard for the market to be efficient.
- **Errors are concentrated at the extremes.** Contracts priced near $0 and $1 are typically thin, and fees are more likely to make trades unprofitable there.

<figure><img src="/images/money-and-banking/prediction-markets/ch-favorite-longshot.svg" alt="Favorite-longshot bias. The horizontal axis is the contract price and the vertical axis is the share of contracts that resolve Yes. A dashed 45 degree line marks the efficient price. The actual curve lies below the line at low prices, where contracts are overpriced and happen less often, and above the line at high prices, where contracts are underpriced and happen more often."></figure>

So what is the verdict? Large prediction markets are at least as accurate as professional forecasters. Prediction markets update every second, so new information is priced in immediately, while professional forecasts only update every few weeks. Small, predictable errors remain, especially in cheap contracts, thin markets, and bad-times outcomes.

## Prediction Markets as a Public Good

Recall that a **Public Good** is a good that is **non-rivalrous** and **non-excludable**. In Chapter 4, we said the benefits of the Fed (employment, price stability, and a well-functioning financial system) are public goods. The accurate forecasts produced by prediction markets are public goods too.

- **Non-Rivalrous**: one person's use of a good does not reduce the amount or quality available to others. Me checking the odds that the Fed raises rates doesn't use up the forecast for you.
- **Non-Excludable**: it is impossible, or very difficult and costly, to stop people from using a good once it exists, even if they haven't paid for it. Anyone can look up the price on Kalshi or Polymarket for free, even if they never trade.

Public goods are typically underprovided, since it is hard to profit from them. Prediction markets provide forecasts that don't exist anywhere else.

1. **When a government shutdown will end.** Businesses in DC can use this to plan staffing.
2. **CPI and jobs numbers.** Surveys give one average as the forecast, and so do most existing forecasts, like the weather. Prediction markets give a range of likelihoods.
3. **Tariffs being imposed or removed.** Importers can decide whether to stock up on inventory.
4. **Court rulings and whether bills pass.** Businesses facing new regulation can decide whether to invest in compliance now or wait.
5. **Who gets nominated or confirmed to key posts**, like the Chair of the Fed. Investors and businesses can anticipate future policy before it is announced.

Suppose you spend weeks researching whether the Fed will raise rates and publish your forecast. You did all the work, and everyone else is a **Free Rider**: someone who benefits from a good, service, or group effort without paying or contributing their fair share. This is why public goods are often underprovided. What's the point of doing the work, then? Prediction markets fix this free-rider problem. You don't sell your research, you trade on it. If you think the Fed is more likely to raise rates than the current implied probability ($$q > p$$), you buy Yes, and if you are correct, you profit.

<figure><img src="/images/money-and-banking/prediction-markets/ch-research.svg" alt="Contract market where demand shifts right from D to D prime while supply stays the same. The price rises from p star to p prime and the quantity rises from Q star to Q prime."></figure>

Your trades move the price toward your belief, and everyone else gets to free-ride on your research. The forecast is a byproduct of people trying to make money. No one has to be told to produce it, just like the invisible hand from Classical Economics. So who pays for the forecast? The traders who were wrong. These markets are zero-sum, so every dollar earned by a correct trader is a dollar lost by an incorrect one.

Who benefits from accurate forecasts? Everyone.

- **Federal Reserve forecasts** tell us where the federal funds rate, inflation, and the economy are likely heading. Businesses can use these to plan ahead, similar to the yield curve, which raises the same question: can people planning for a recession cause the recession itself? Forecasts of the federal funds rate are also helpful when considering large purchases.
- **Politics and policy** forecasts tell businesses and individuals about likely tax, trade, and regulatory policy. Will tariffs go up or down? Will the government shut down?
- **Weather** forecasts are helpful for all the same reasons regular weather forecasts are.
- **Sports** forecasts help fans decide whether to buy tickets and help local businesses decide how much to staff and stock. These are probably the least valuable forecasts for society.

None of these people have to pay or trade to benefit. Prediction markets reduce uncertainty, which is valuable since people are risk averse, and they let people, businesses, and governments make better decisions. The forecast is free to everyone and paid for by incorrect traders.

## Insider Trading

**Insider Trading** is trading on important information that is not public, typically obtained through a job or position of trust. Once an insider trades, the price moves and reflects their information too.

Suppose an insider believes an event is almost certain ($$q \approx 1$$) and the price is $0.15.

$$
E[\text{Profit of buying Yes}] = q - p \approx \$1 - \$0.15 = \$0.85
$$

Their expected profit is huge, so they should buy as many Yes contracts as they can. The price rises dramatically to reflect what they know. The insider makes the forecast more accurate, which improves the public good. So should we allow insider trading in prediction markets? First, consider some examples.

### Examples

**The 2025 Nobel Peace Prize.** The eventual winner, María Corina Machado, sat at a 1% to 4% chance of winning for months. About 10 hours before the announcement, after the decision had been made, her price jumped to $0.73. A few accounts drove the jump with trades made around midnight in Norway, and three accounts combined made about $90,000. The Nobel Institute confirmed the information had leaked illegally. The market "knew" the winner about 10 hours before the announcement, and the new information was made public through the price.

**President Trump's teleprompter operator.** **Mention Markets** are contracts on whether a public speaker (the president, the Chair of the Fed, etc.) says a specific word or phrase, such as "Will the president say 'fake news' during his address?" Gabriel Perez had operated President Trump's teleprompter since 2016, so he saw draft speeches before they were delivered. From December 2025 to February 2026, he traded on mention markets about Trump's speeches and made about $107,500. He even sold positions mid-speech when Trump skipped lines containing the words he had bet on. Kalshi's surveillance flagged the trades and referred them to the CFTC. Perez had to return all of his profits, paid a $65,000 fine, and received a three-year trading ban. Notice that Perez made the prices more accurate than they would have been without his trading.

**The Maduro raid.** From December 27 to January 3, a new account placed 13 bets, totaling about $33,000 at long odds, that Maduro would be out of power by January 31, 2026. The US captured Maduro on January 3, and the account made a profit of about $410,000. Polymarket flagged the account and referred it to the Department of Justice. A special forces soldier involved in planning the operation was charged with commodities fraud, wire fraud, and theft of government information. This example shows that the price itself can leak secrets. The more efficient a market is, the harder it is to keep secrets.

### Should Insider Trading Be Legal?

Insider trading in prediction markets is essentially banned in the US.

- The CFTC bans trading on information that was stolen or that you had a duty to keep confidential.
- Government employees cannot trade on nonpublic government information.
- Kalshi and Polymarket ban employees of source agencies and anyone trading on information from their job.

**The case for allowing insider trading:** the whole point of making prediction markets legal is to get accurate forecasts, and insider trading improves forecasts. Insiders produce the most accurate forecast possible, since they are the only ones with the private information needed to beat the market.

**The case against insider trading:**

- **The information isn't theirs.** The employer (the Nobel Committee, the White House, the military) spent time and money producing the information. It allowed the employee to know it, often under an NDA, but not to trade on it. When insiders profit from something that isn't theirs, organizations share less information internally, trust fewer people, and spend more on security, which isn't good for anyone.
- **Moral hazard.** Moral hazard is when one party in a transaction acts in a way that hurts the other party after the transaction has already occurred or been agreed to. An insider who can secretly change the outcome of the event they bet on hurts everyone who bet on the other side. A speechwriter can write certain words into a speech, causing the event to occur. This is similar to an athlete betting on their own team to lose. The contract isn't forecasting the event anymore, it is causing it.
- **Adverse selection drives traders out.** Market makers who lose to insiders widen their spreads or exit the market to protect themselves. Uninformed traders realize they keep losing and leave. But the losers are the ones who fund the forecast. If they leave, the market becomes thin and less accurate, and if enough of them leave, the market stops existing and we lose the forecast entirely.
- **Prices can leak secrets.** Decisions like military operations, court rulings, and Fed decisions are made expecting them to stay secret until they are announced.

There is a tradeoff between any single forecast being accurate, thanks to insiders, and every other market being accurate. Prediction markets require two things to be true: contracts must resolve correctly ($$e \approx 0$$), and the game can't be rigged by insiders. These create trust, which lets us all benefit from accurate forecasts. Trust has been important in many of the markets we have studied. The goldsmiths' IOUs required trust that people could get their gold back. Fiat money works because people trust the government backing it. Classical economics works when people trust financial markets.

## Using Prediction Markets to Hedge

Who trades in prediction markets?

1. **Speculators**, who believe $$q \neq p$$, so $$E[\text{Profit}] > 0$$.
2. **Insiders**, who know more than the market ($$q \neq p$$), so $$E[\text{Profit}] > 0$$.
3. **Hedgers**, who trade even at an expected loss ($$E[\text{Profit}] \leq 0$$).

**Hedging** is taking a position that reduces a risk you already face. You aren't necessarily trying to profit from the trade. You are trying to make your outcome more certain at the expense of potential return.

### Futures Contracts

**Futures Contracts** are agreements to buy or sell a set quantity of something at a set price on a future date. The price is agreed upon today, but the exchange happens later. They are most common in agriculture, for goods like corn and other grains, and also exist for other commodities, interest rates, and currencies.

Suppose a farmer will harvest 20,000 bushels of corn in December. The price of corn in December could be $3.80 or $5.20, so the farmer sells a December futures contract at $4.40 per bushel.

If corn falls to $3.80,

$$
\begin{aligned}
\text{Revenue from corn} &= 20{,}000 \times \$3.80 = \$76{,}000 \\
\text{Revenue on futures contract} &= (\$4.40 - \$3.80) \times 20{,}000 = \$12{,}000 \\
\text{Total revenue} &= \$88{,}000
\end{aligned}
$$

If corn rises to $5.20,

$$
\begin{aligned}
\text{Revenue from corn} &= 20{,}000 \times \$5.20 = \$104{,}000 \\
\text{Revenue on futures contract} &= (\$4.40 - \$5.20) \times 20{,}000 = -\$16{,}000 \\
\text{Total revenue} &= \$88{,}000
\end{aligned}
$$

The futures contract guarantees the farmer $88,000 no matter what happens. But why hedge if the expected profit is negative? Suppose there is a 60% chance corn rises to $5.20 and a 40% chance it falls to $3.80.

$$
\begin{aligned}
E[\text{Price}] &= 0.60 \times \$5.20 + 0.40 \times \$3.80 = \$4.64 \\
E[\text{Revenue on futures}] &= (\$4.40 - \$4.64) \times 20{,}000 = -\$4{,}800 \\
E[\text{Revenue without hedging}] &= \$4.64 \times 20{,}000 = \$92{,}800 \\
E[\text{Revenue with hedging}] &= \$4.40 \times 20{,}000 = \$88{,}000
\end{aligned}
$$

The farmer gives up $4,800 of expected revenue to remove $28,000 worth of risk. Why would anyone do this? Because people are risk averse. Suppose the farmer has $80,000 in loan payments. With revenue of $76,000, they couldn't make the payments. Hedging guarantees they can pay and stay in business. This is the same logic as insurance. Insurance has a negative expected profit for the buyer (otherwise the insurance company couldn't make a profit), but people buy it anyway to prevent a catastrophe.

Futures markets have two problems. First, futures only exist for certain things. What if you want to hedge against a government shutdown or a tariff? Second, futures contracts are large, often with millions of dollars of exposure, which puts them out of reach for small businesses and individuals. Event contracts solve both problems.

### Hedging with Event Contracts

Suppose the farmer uses an event contract instead: "Corn is below $4.40 per bushel on December 1." The Yes contract trades at $0.40 ($$p = 0.40$$). The farmer is hurt if corn is low, so they buy $$N$$ Yes contracts.

If corn falls to $3.80, the Yes contracts pay $1 each. If corn rises to $5.20, they pay $0.

$$
\begin{aligned}
\text{Revenue if corn falls} &= \$76{,}000 + N(\$1 - \$0.40) = \$76{,}000 + \$0.60N \\
\text{Revenue if corn rises} &= \$104{,}000 - N \times \$0.40
\end{aligned}
$$

Choose $$N$$ so revenue is the same either way.

$$
\begin{aligned}
\$76{,}000 + \$0.60N &= \$104{,}000 - \$0.40N \\
\Rightarrow N &= 28{,}000 \text{ contracts} \\
\text{Total revenue} &= \$76{,}000 + \$0.60(28{,}000) = \$92{,}800
\end{aligned}
$$

Without hedging, the farmer expects $92,800, but revenue could be as low as $76,000. With hedging, revenue is $92,800 with certainty.

**Hedging a rate hike.** Suppose a business has an $800,000 variable-rate loan tied one-to-one to the federal funds rate, so a 0.25% increase in the federal funds rate raises its loan rate by 0.25%. If the Fed raises rates by 0.25 percentage points,

$$
\text{Extra interest} = 0.0025 \times \$800{,}000 = \$2{,}000
$$

A Yes contract on the Fed raising rates by 0.25 percentage points costs $0.70 ($$p = 0.70$$), so

$$
E[\text{Cost}] = 0.70 \times (-\$2{,}000) + 0.30 \times \$0 = -\$1{,}400
$$

The firm will owe either $0 more or $2,000 more. Suppose it buys $$N$$ Yes contracts.

$$
\begin{aligned}
\text{Profit if the Fed hikes} &= -\$2{,}000 + N(\$1 - \$0.70) = -\$2{,}000 + \$0.30N \\
\text{Profit if the Fed doesn't hike} &= -N \times \$0.70
\end{aligned}
$$

The firm should choose $$N$$ so there is no uncertainty about its profits.

$$
\begin{aligned}
-\$2{,}000 + \$0.30N &= -N \times \$0.70 \\
\Rightarrow N &= 2{,}000 \text{ contracts}
\end{aligned}
$$

With 2,000 contracts, the company loses $1,400 no matter what, but it never loses $2,000. Two takeaways:

1. Buy one contract for every dollar you would lose if the event occurs.
2. The guaranteed loss is $$p \times \text{Loss if the event occurs} = 0.70 \times \$2{,}000 = \$1{,}400$$. This is the same as the expected cost without hedging, but now it is certain.

**Hedging a government shutdown.** Consider a small business that works as a federal contractor and loses $40,000 if the government shuts down. Unlike federal employees, contractors generally don't receive back pay after a shutdown. No futures contract exists for a government shutdown, but an event contract does: "The government shuts down before December 1." The Yes contract is priced at $0.30 ($$p = 0.30$$), but the firm believes a shutdown is less likely than the market does ($$q = 0.25$$).

$$
E[\text{Revenue unhedged}] = 0.25 \times \$0 + 0.75 \times \$40{,}000 = \$30{,}000
$$

The firm will earn either $0 or $40,000. Suppose it buys $$N$$ Yes contracts.

$$
\begin{aligned}
\text{Revenue if shutdown} &= \$0 + N(\$1 - \$0.30) = \$0.70N \\
\text{Revenue if no shutdown} &= \$40{,}000 - N \times \$0.30
\end{aligned}
$$

Choose $$N$$ so there is no uncertainty.

$$
\begin{aligned}
\$0.70N &= \$40{,}000 - \$0.30N \\
\Rightarrow N &= 40{,}000 \text{ contracts} \\
\text{Revenue} &= \$0.70(40{,}000) = \$28{,}000
\end{aligned}
$$

The firm expects to lose money on the contracts.

$$
E[\text{Profit on contracts}] = (q - p) \times N = (0.25 - 0.30) \times 40{,}000 = -\$2{,}000
$$

Unhedged, the firm expects $30,000 in revenue, but it could earn $0 or $40,000. Hedged, it earns $28,000 for certain. The firm gives up $2,000 in expected revenue so that it never earns $0. Again, this is the same logic as insurance: a small certain cost to avoid a large loss.

### Hedging and the Bad-Times Bias

Recall that Yes contracts on bad outcomes are slightly overpriced. Hedging helps explain why. Hedgers buy Yes on bad outcomes regardless of their beliefs $$q$$. Business owners buy "Fed raises rates," and workers buy "Unemployment rises." Hedgers add demand beyond the traders who think $$p \neq q$$, so demand increases and the price rises above the true probability.

<figure><img src="/images/money-and-banking/prediction-markets/ch-hedgers.svg" alt="Low probability contract market where hedgers shift demand right from D to D prime while supply stays the same. The price rises from p star to p prime and the quantity rises from Q star to Q prime."></figure>

### Downsides of Event Contracts

Event contracts are not perfect substitutes for futures contracts.

1. **Payoffs are all or nothing.** An event contract only pays if the event happens. What if the Fed raises rates by 0.50%? A contract on a 0.25% increase only pays as if rates rose 0.25%, so you may have to buy multiple contracts at different thresholds. Futures gain value with every cent or percentage point, so there is no need for multiple contracts.
2. **Event contracts cost money up front.** Businesses must pay for the contract today whether or not the event occurs, which makes it more like an insurance premium than a futures contract. Futures contracts cost nothing to enter. Gains and losses are paid as the price moves, not up front.

## Key Terms

<div class="key-terms" markdown="1">

**Adverse Selection**: When one side of a transaction has more or better information than the other and selects into the market, hurting the less informed side

**Asymmetric Information**: When one side of a deal or transaction knows more than the other side, typically leading to adverse selection or moral hazard

**Derivatives**: Contracts whose value comes from something else, such as an asset, a price, or an event. Examples include futures, options, and swaps

**Event Contract**: A contract, traded on a designated contract market, that pays $1 if the stated event happens and $0 if it doesn't

**Favorite-Longshot Bias**: The tendency for unlikely outcomes (longshots or underdogs) to be overpriced and likely outcomes (favorites) to be underpriced, common in event contracts and sports gambling

**Free Rider**: Someone who benefits from a good, service, or group effort without paying or contributing their fair share, which often leads to public goods being underprovided

**Futures Contracts**: An agreement to buy or sell a set quantity of something at a set price on a future date, most common in agriculture for goods like corn and other grains

**Hedging**: Taking a position that reduces a risk you already face

**Implied Probability**: Probability of an outcome that is embedded in the price of the contract

**Insider Trading**: Trading on important information that is not public, typically obtained through a job or position of trust

**Market Makers**: Traders who always post prices to buy (bid price) and sell (ask price)

**Mention Markets**: Contracts on whether a public speaker (the president, the Chair of the Fed, etc.) says a specific word or phrase

**Moral Hazard**: When one party in a transaction acts in a way that hurts the other party after the transaction has already occurred or been agreed to

**Non-Excludable**: When it is impossible (or very difficult and costly) to stop people from using a good, service, or resource once it exists, even if they haven't paid for it

**Non-Rivalrous**: When one person's use or consumption of a good or resource does not reduce the amount or quality available to others

**Oracle**: A system that reports a real-world outcome, which determines the winning (paying) and losing sides of an event contract

**Public Good**: A good that is non-rivalrous and non-excludable

**Resolution Risk**: Risk that a contract resolves differently from what actually happened, causing it to pay out incorrectly

**Resolution Rules**: The written terms, set before trading begins, that determine how a contract resolves

**Source Agencies**: Official sources used to determine the initial outcome of a contract

**Thin Markets**: Markets with few trades or participants

</div>

## Practice Problems

{% include money-and-banking/problems/prediction-markets.md %}
