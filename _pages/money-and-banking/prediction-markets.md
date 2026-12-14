---
chapter: 12
title: "Chapter 12: Prediction Markets"
permalink: /money-and-banking/prediction-markets/
---

{% include money-and-banking/toc %}

Prediction markets let people trade on whether something will happen: who wins an election, whether the Fed raises rates, whether it rains on Saturday in NYC. Platforms like Kalshi and Polymarket have grown quickly. This chapter covers how contracts are priced, why their prices work as probabilities, how contracts are resolved, and how businesses can use them to manage risk.

## Basics

An **Event Contract** is a contract that pays $1 if the stated event happens and $0 if it doesn't. It is similar to a zero coupon bond from {% include money-and-banking/chapter page="bonds" %}. There are no coupon payments, it makes one payment of $0 or $1 at maturity, its price is set by supply and demand, and there is some chance you don't receive payment from the contract.

Consider a contract on which party wins the next presidential election. Suppose you buy 200 Democratic party (Yes) contracts for $116 ($0.58 per contract). If a Democrat wins, you get $200, a profit of $84. Otherwise, you get $0 and lose your $116.

The price also tells us what the market thinks will happen. **Implied Probability** is the probability of an outcome that is embedded in the price of the contract. It is simply the price. If Democratic party (Yes) sells for $0.58, the market implies the Democratic party has a 58% chance of winning.

The platform (Kalshi or Polymarket) never sells contracts itself. It is a middleman implicitly running two markets for each event contract.

1. **Primary market**: the platform matches someone who wants to buy Yes with someone who wants to buy No. Contracts are created and sold in pairs, so for every Yes there is a No. The platform holds the money until the event resolves, then pays $1 per correct contract.
2. **Secondary market**: the platform matches someone who wants to buy Yes with someone who wants to sell Yes. No new contracts are created. Anyone holding a contract can sell it at any moment, which lets them "cash out" whenever they want.

### Is This Legal?

As of 2027, prediction markets are available in almost every state, even where sports betting and online betting are not legal. The platform matches traders rather than betting against them, so there is no house like in a casino.

Platforms argue their contracts are **Derivatives**. Derivatives are contracts whose value comes from something else, such as an asset, a price, or an event. Examples include futures, options, and swaps. Here, the value comes from whether an event occurs. Derivatives fall under federal law rather than state law. They are regulated by the Commodity Futures Trading Commission (CFTC) and must be traded on a Designated Contract Market (DCM), which Kalshi and Polymarket are.<sup class="fn-ref" id="fnref-1"><a href="#fn-1" aria-label="Footnote 1">1</a></sup>

Many states argue that sports contracts are gambling. Arguing, there is no real difference between betting on the Atlanta Falcons to win and buying a contract that pays if the Atlanta Falcons win. The CFTC can block any contract having to do with terrorism, war, gaming, or illegal activity if it is contrary to the public interest, and many states claim sports contracts are gaming but that has yet to be tested much judicially. However, election contracts have been largely determined to not be gaming implying event contracts about politics are derivatives regulated by the CFTC, not the states.

Courts have disagreed on the legality of event contracts. On April 6, 2026, the federal appeals court covering New Jersey ruled that the contracts are derivatives, implying they are legal federally, while the federal appeals court covering Nevada ruled that they are sports gambling on August 28, 2026, implying it is up to the states to regulate them. In September 2026, New Jersey asked the Supreme Court to settle the question.

Compare this to traditional sports betting, either in person at a casino or through a sportsbook app. As of 2027, 39 states and Washington, DC allow some form of it. Of those, 28 states and DC allow both in-person and online betting, 8 states allow in-person betting only, and 3 allow online betting only. The other 11 states do not allow it at all.

<figure class="map"><img src="/images/money-and-banking/prediction-markets/ch-sports-betting-map.svg" alt="Map of legal sports betting by state as of 2027. Both in-person and online betting are legal in 28 states and Washington, DC. In-person betting only is legal in 8 states: Mississippi, Montana, Nebraska, New Mexico, North Dakota, South Dakota, Washington, and Wisconsin. Online betting only is legal in 3 states: Tennessee, Vermont, and Wyoming. Sports betting is not legal in 11 states: Alabama, Alaska, California, Georgia, Hawaii, Idaho, Minnesota, Oklahoma, South Carolina, Texas, and Utah."></figure>

### Event Contracts vs Other Assets

The tables below compare event contracts to futures contracts, which we will see again when we talk about hedging, and to regular sports bets.

| <span class="visually-hidden">Feature</span> | Underlying Asset | Futures Contract | Event Contract |
|:---|:---|:---|:---|
| What you buy | A bushel of wheat | An agreement to buy 5,000 bushels of wheat at $5.50 per bushel on July 1 | A contract that pays $1 if wheat is above $5.50 per bushel on July 1 |
| What you own | Physical wheat | An obligation to buy wheat at $5.50 | A claim to $1 if the event happens |
| Underlying asset | Itself | Wheat | Wheat |
| Value comes from | Supply and demand for wheat | The price of wheat | The price of wheat |
| If wheat's price rises | You gain | You gain on every bushel | The contract is more likely to pay, so its price rises |
| Regulated by | Not a financial product | CFTC | CFTC |

| <span class="visually-hidden">Feature</span> | Sportsbook Bet | Kalshi Contract |
|:---|:---|:---|
| What you buy | A $140 bet to win $60 on the Braves | 200 Braves (Yes) contracts at $0.70 ($140) |
| What you own | A claim against the sportsbook | A claim to $1 per contract if the Braves win |
| Underlying asset | None | None |
| Value comes from | The game | The game |
| If the Braves take the lead | Only the sportsbook's cash out offer changes | The contract is more likely to pay, so its price rises |
| Regulated by | State gaming commission | CFTC (disputed) |

### How Platforms Make Money

Platforms hold the money until a contract resolves, and they never take a portion of the winnings. Instead, they charge a fee when a trade occurs.<sup class="fn-ref" id="fnref-2"><a href="#fn-2" aria-label="Footnote 2">2</a></sup> The fee is charged when a contract is bought and when it is sold, including on the secondary market, but not when it resolves. Kalshi's fee is below, and Polymarket's is structured similarly although most complicated.

$$
\text{Kalshi's Fee} = 0.07 \times \text{Number of Contracts} \times \text{Price} \times (1 - \text{Price})
$$

On the $116 purchase of 200 Democratic party (Yes) contracts, the fee is

$$
\text{Kalshi's Fee} = 0.07 \times 200 \times 0.58 \times (1 - 0.58) = \$3.4104 \approx \$3.42
$$

Fees always round up. Fees are highest on contracts priced near $0.50 and fall as the price nears $0 or $1, so a trade at $0.25 per contract will have the same fee as one at $0.75 as long as it includes the same number of contracts. Since platforms earn their money on every trade, they don't care who wins. Their goal is to maximize trading volume.

## Pricing Contracts

Why would anyone buy or sell a contract? Because they want to make money! A profit opportunity exists as long as one's belief of the actual probability differs from the implied probability. Let $$p$$ be the price (the implied probability) and $$b$$ be your belief that the event happens.

- If $$p < b$$, you think the event is more likely than the market does. This makes buying Yes contracts or selling No contracts profitable.

$$
E[\text{Profit of buying Yes or selling No}] = b \times \$1 - p = b - p > \$0
$$

- If $$p > b$$, you think the event is less likely than the market does. This makes buying No contracts or selling Yes contracts profitable. A No contract costs $$1 - p$$ and pays $1 with probability $$1 - b$$, so

$$
E[\text{Profit of buying No or selling Yes}] = (1 - b) - (1 - p) = p - b > \$0
$$

Suppose a contract on the Fed raising interest rates is priced at $0.45, and you believe there is a 55% chance the Fed raises rates. Your expected profit on 400 contracts is

$$
\begin{aligned}
E[\text{Profit per contract}] &= 0.55 \times \$1 - 0.45 = \$0.10 \\
E[\text{Profit on 400 contracts}] &= \$0.10 \times 400 = \$40
\end{aligned}
$$

The gap between $$p$$ and $$b$$ must be big enough that you still profit after the fee.

$$
\begin{aligned}
\text{Kalshi's Fee} &= 0.07 \times 400 \times 0.45 \times (1 - 0.45) = \$6.93 \\
E[\text{Profit, net of fees}] &= \$40 - \$6.93 = \$33.07
\end{aligned}
$$

Now suppose a Yes contract on "Will the economy enter a recession this year?" trades at $0.30, and you think there is only an 18% chance of a recession. Since $$b = 0.18 < p = 0.30$$, you think a recession is less likely than the market does, so you buy No contracts at $$1 - 0.30 = \$0.70$$ each. Ignoring fees, buying 500 of them gives

$$
\begin{aligned}
E[\text{Profit of buying No}] &= p - b = 0.30 - 0.18 = \$0.12 \text{ per contract} \\
E[\text{Profit of buying 500}] &= \$0.12 \times 500 = \$60
\end{aligned}
$$

Remember, when you buy Yes, someone else is buying No. Just like in the stock market, someone always takes the other side of your trade. We are also assuming traders are risk neutral. Risk averse traders need a larger gap between $$p$$ and $$b$$ before they are willing to trade.

### The Market for a Contract

We can now draw the market for any Yes contract.

- **Demand** is the traders who think $$b > p$$, so they buy Yes. The lower the price, the better the deal they think they are getting, so the quantity they demand increases.
- **Supply** is the traders who think $$b < p$$, so they buy No. The higher the price of Yes, the cheaper No is, the better the deal they think they are getting, so the quantity they supply increases (i.e., they are willing to sell more).

The most a contract can pay is $1, so no one will ever pay more than that for a contract, and the least it can pay is $0, so no one will ever sell for less than that. This makes $1 a price ceiling and $0 a price floor for event contracts. Since any transaction requires fees to be paid, no one can profit at $1. Additionally, no contract is ever certain to pay or certain not to pay until after it has already resolved, so the price can get very close to $1 or $0 but never actually reach them. They act like asymptotes for the supply and demand curves.

<figure><img src="/images/money-and-banking/prediction-markets/ch-market.svg" alt="Contract market. Supply and demand cross at the price p star and quantity Q star. The vertical axis is the price, which is also the implied probability, and runs from $0, or 0%, to $1, or 100%."></figure>

Equilibrium is where the quantity of money betting the price is too low equals the quantity of money betting the price is too high. That equilibrium price is the implied probability: the market's consensus belief that the event will occur, weighted by money.

## Why Price Equals Implied Probability

Suppose inflation is suddenly believed to be high. The Fed may want to raise interest rates to decrease the money supply and slow inflation. Consider the market for "Will the Fed raise interest rates at its next meeting?" This will increase traders' belief that interest rates will rise, $$b$$.

- More traders now think the contract is underpriced ($$b > p$$, so $$E[\text{Profit}] > 0$$). More people want to buy Yes, so demand increases.
- Fewer traders think the contract is overpriced ($$b < p$$). Fewer people want to buy No, so supply decreases.

<figure><img src="/images/money-and-banking/prediction-markets/ch-price-up.svg" alt="Contract market where demand shifts right to D prime and supply shifts left to S prime. The price rises from p star to p prime while the quantity stays at Q star."></figure>

Thus, people who were considering selling may now consider buying more contracts, causing those on the supply side of the market to switch to the demand side. Overall, this increases the price of the contract, matching the change in people's belief that the event will occur. The new price $$p'$$ is where the same amount of money bets the contract is undervalued as overvalued, similar to $$p$$ with the old beliefs $$b$$. The change in quantity is ambiguous due to the law of concurrent shifts.

Now consider the same contract, but new data shows the unemployment rate increased last month. The Fed is now likely to engage in expansionary monetary policy: increasing the money supply and lowering the federal funds rate, which lowers all interest rates. Thus, people will believe it is less likely that interest rates increase at the next meeting, meaning $$b$$ decreases.

- Fewer traders think the contract is underpriced, so fewer people want to buy Yes. Demand decreases.
- More traders think the contract is overpriced, so more people want to buy No. Supply increases.

<figure><img src="/images/money-and-banking/prediction-markets/ch-price-down.svg" alt="Contract market where demand shifts left to D prime and supply shifts right to S prime. The price falls from p star to p prime while the quantity stays at Q star."></figure>

The price decreases to match the new beliefs, and again the change in quantity is ambiguous.


### First Movers and Market Makers

As in the stock market, first movers make the largest profit. The biggest expected profit exists right after news comes out, before the price adjusts, so those who act on new information before anyone else earn the most. But prediction markets are a zero-sum game (before fees), so who loses to the first movers? Usually the market makers.

**Market Makers** are traders who always post prices to buy (the bid price) and sell (the ask price). They earn the spread between the two prices, which is most commonly $0.01, and they don't care about the outcome. Market makers face **Asymmetric Information**, since other traders may know more than they do. The danger is **Adverse Selection**, because the traders who choose to take their prices are often the ones who know something they don't. When news changes people's beliefs, first movers immediately trade at the market makers' old prices, using information the market makers haven't priced in yet.<sup class="fn-ref" id="fnref-3"><a href="#fn-3" aria-label="Footnote 3">3</a></sup>

Consider a market on "Will interest rates increase?" around the time of a CPI report. Market makers are willing to buy Yes at $0.52 and sell Yes at $0.53, earning $0.01 for each pair of trades. The implied probability is about 52.5%. Then the report says inflation is higher than expected, and people now think there is a 70% chance rates increase. First movers act immediately while the prices are still $0.52 and $0.53. They buy Yes at $0.53, since they now believe it is worth $0.70, and no one sells Yes to the market makers for $0.52. The market makers lose to everyone who acts on the new information before they update their prices.<sup class="fn-ref" id="fnref-4"><a href="#fn-4" aria-label="Footnote 4">4</a></sup>

## Resolution of Contracts

**Resolution Rules** are the written terms, set before trading begins, that determine how a contract resolves. They include:

- **Resolution source**: where the outcome comes from.
- **End date**: when the contract can resolve.
- **Edge cases**: what happens in unusual but predictable situations.

The title describes the question, but the rules are the contract. Take "Will the Fed raise interest rates at its December meeting?" The source is the FOMC statement on the Federal Reserve's website, and the contract resolves Yes if the FOMC raises its federal funds rate target. But what if the Fed raises rates at an emergency meeting in November instead? The rules settle predictable edge cases like this before trading begins, often because they have come up in similar contracts before.

### Resolution Risk

**Resolution Risk** is the risk that a contract resolves differently from what actually happened, causing it to pay out incorrectly. Most resolutions are straightforward: who wins a game or an election, whether a major event happens on or before a certain day, or whether an asset reaches a certain price. Others are much harder.

- **Will there be a ceasefire?** What exactly counts as a ceasefire? What if it is broken the following day?
- **Will the Chair of the Fed say "recession" at their next press conference?** Does "recessionary" count?
- **Will the unemployment rate be above 4.5% on this date?** The BLS issues initial unemployment numbers, then revises them as more data becomes available.

Let $$e$$ be the probability that a contract resolves incorrectly. For a trader with belief $$b$$, a Yes contract pays $1 if the event happens and resolves correctly, or if the event doesn't happen but resolves incorrectly.

$$
\begin{aligned}
Pr(\text{Event occurs, resolved Yes}) &= b(1 - e) \\
Pr(\text{Event doesn't occur, resolved Yes}) &= (1 - b)e \\
\Rightarrow E[\text{Your payoff of Yes}] &= b(1 - e) \times \$1 + (1 - b)e \times \$1
\end{aligned}
$$

Since the price is where traders' expected payoffs balance, the implied probability now reflects beliefs about both the event and the resolution, not the event alone.

Suppose you believe there is an 80% chance the Fed raises the federal funds rate ($$b = 0.80$$). If there is no chance of an incorrect resolution ($$e = 0$$), the expected payoff equals your belief.

$$
E[\text{Your payoff of Yes}] = 0.80(1 - 0) \times \$1 + (1 - 0.80)(0) \times \$1 = \$0.80
$$

With a 20% chance of an incorrect resolution,

$$
\begin{aligned}
E[\text{Your payoff of Yes}] &= 0.80(1 - 0.20) \times \$1 + (1 - 0.80)(0.20) \times \$1 \\
&= \$0.64 + \$0.04 \\
&= \$0.68 < \$0.80
\end{aligned}
$$

And with a 50% chance,

$$
\begin{aligned}
E[\text{Your payoff of Yes}] &= 0.80(1 - 0.50) \times \$1 + (1 - 0.80)(0.50) \times \$1 \\
&= \$1 \times 0.50 \times (0.80 + 0.20) \\
&= \$0.50
\end{aligned}
$$

As the chance of an error increases, the expected payoff moves away from your belief and toward $0.50. When $$e = 0.50$$, the contract is a coin flip, and your beliefs have no effect on your expected payoff.<sup class="fn-ref" id="fnref-5"><a href="#fn-5" aria-label="Footnote 5">5</a></sup> The price then tells us nothing about the probability of the event. For the implied probability to reflect the probability of the event, there must be little chance of error ($$e$$ close to 0). This is why it is so important for prediction markets to set rules that resolve contracts correctly and credibly.

Kalshi and Polymarket each have their own system for disputed resolutions. Kalshi's is centralized: Kalshi settles the market, traders can dispute it, and Kalshi's Outcome Review Committee handles disputed outcomes. Polymarket's is decentralized: disputed resolutions are ultimately decided by a vote.

### Kalshi's Centralized Resolution

Each Kalshi contract names its **Source Agencies**, the official sources used to determine the initial outcome, before trading begins. Examples include the Federal Reserve, the Bureau of Labor Statistics, stock market indices, the National Weather Service, Associated Press election race calls, sports leagues like the NFL and NBA, Billboard chart positions, and Rotten Tomatoes movie scores. Kalshi compares the source to the rules and settles the market, and unclear or disputed outcomes go to its Outcome Review Committee.

There are several checks on Kalshi:

- All rules and sources are filed with the CFTC before trading begins, and Kalshi answers to the CFTC if it breaks its own rules.
- Kalshi never takes a side. It has already earned its money through fees on trading, so its profits don't depend on the resolution.
- If Kalshi keeps getting resolutions wrong, people will stop trading on its platform, so it has every incentive to get them right.
- Employees of source agencies are banned from trading contracts settled by their agency, though it is unclear how far the ban extends to people close to them.

The weakness is that you must trust one decision maker, and Kalshi has made mistakes. It once listed the San Francisco Unified School District as the source for a 49ers total points market, and only corrected it after a journalist wrote about it.

### Polymarket's Oracle

Polymarket resolves its contracts with an **Oracle**, which is best thought of as code that enforces the rules of the resolution process. People supply the answers, and the oracle itself never decides anything. Polymarket uses the Universal Market Access (UMA) Optimistic Oracle, built by Risk Labs, an organization separate from Polymarket. The process has seven steps.

1. **Market creation**: Polymarket writes the resolution rules and submits the question to UMA's Optimistic Oracle.
2. **Proposal**: after the event or end date, a proposer submits the outcome to the oracle with a $750 bond.
3. **Challenge period (2 hours)**: anyone can dispute by posting a matching $750 bond. If no one does, the oracle takes the proposal as the resolution, and the proposer gets their bond back plus a small reward, usually a few dollars. Over 99% of markets go undisputed.
4. **First dispute**: the oracle throws out the proposal and opens a new proposal round, so the process starts again. The proposer gets their $750 bond back.
5. **Second dispute**: if the new proposal is also disputed, the oracle sends the question to a vote of UMA token holders. UMA is a cryptocurrency that gives you the ability to vote on disputed resolutions.
6. **Debate and voting period (3 to 4 days)**: both sides post evidence publicly. Voters must stake (lock up) their tokens, so they have something to lose and vote for what they believe is correct. They cannot sell or move their tokens until the vote is over. Staking more tokens means risking more and gives you a larger say in the vote. Votes are hidden until everyone has voted, so voters can't coordinate. The majority decides the final resolution.
7. **Settlement**: among proposers and disputers, the losing side forfeits its bond, and the winning side gets its bond back plus half of the loser's bond ($375). Among voters, those in the minority and those who didn't vote lose 0.1% of their stake, which is paid to the majority voters. Finally, the winning contract pays $1 and the losing contract pays $0.

Suppose a proposer resolves a contract as Yes, and you are 85% sure the proposal is wrong. The proposal is in its second round, so if you dispute by posting a $750 bond, the question goes to a vote. Assume the voters decide correctly. If you are right, you get your bond back plus $375, and if you are wrong, you lose your $750 bond. Should you dispute? Yes!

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

You must be more than two-thirds (about 66.7%) sure. Winning pays half of what losing costs, so only those fairly confident the proposal is wrong should dispute. This threshold doesn't depend on the contract's price or how many contracts trade, as long as the disputer holds no position in the market.

This is how the oracle discourages manipulation at every step:

- **Proposers** risk $750 every time they propose and lose it if their proposal is wrong. False proposals are easy to catch, since anyone can check the source within minutes. Correct proposers get their money back plus a reward.
- **Disputers** earn $375 for disputing a false proposal and lose $750 for disputing a correct one.
- **Voters** gain tokens for voting with the majority and lose tokens for voting with the minority. Since votes are hidden until everyone has voted, copying and collusion are harder, and each voter has to guess how others will vote.

The oracle does not make manipulation impossible.

1. **"Ukraine agrees to Trump mineral deal before April?"** Yes jumped from $0.09 to about $1 out of nowhere and resolved Yes, even though no deal was signed. One UMA whale contributed 5 million tokens through 3 accounts, accounting for 25% of all votes, which led to an incorrect, premature resolution. Polymarket called it unprecedented but refused refunds.
2. **UFO files declassification.** On 12/6/25, the price went from $0.05 to $0.90 after someone proposed that some procedural government documents counted as declassification. The $16 million market resolved Yes, even though no documents were released.

There have been a handful of contracts where manipulation was suspected, and as of 2027, Polymarket has never overturned a resolution determined by the oracle, even when it publicly called a resolution incorrect. In theory, you could still manipulate a market by taking a large position and buying many UMA tokens. UMA's market capitalization is only about $35 million as of 2027. However, market manipulation is illegal and subject to CFTC fines and penalties. Like Kalshi, Polymarket has a vested interest in making sure people trust its resolutions, since one scandal could drive people off its platform.

| <span class="visually-hidden">Feature</span> | Kalshi | Polymarket |
|:---|:---|:---|
| Who reports the outcome | Kalshi | An approved proposer, with a $750 bond |
| Who can challenge | Traders ask Kalshi to review | Anyone, with a $750 bond |
| Final say | Outcome Review Committee | Vote of staked UMA token holders |
| Cost of being wrong | CFTC action and lost traders | Lost bond or staked tokens |
| Time to settle | Usually within a day | 2 hours to 6 days |
| You must trust | Kalshi and the CFTC | Incentives |

## Are Prediction Markets Efficient?

Recall the Efficient Market Hypothesis from {% include money-and-banking/chapter page="active-vs-passive-investing" %}: prices reflect all available information. Prediction markets are built to satisfy the conditions that make markets efficient. Here is why their prices reflect all available information.

1. **Skin in the game.** Traders lose money when they are wrong, so beliefs are backed by money rather than cheap talk. People aren't trading on hopes or wishes. For example, I am much less likely to bet on the Falcons to win than I am to say the Falcons are going to win.
2. **A first-mover advantage.** News creates a profit opportunity, so professionals trade on it immediately, and the price adjusts within split seconds, just like in the stock market.
3. **Money-weighted beliefs.** The price is where the money betting it's too high equals the money betting it's too low. The price $$p^*$$ is the weighted average of all traders' beliefs $$b_i$$.
4. **Anyone can trade.** A trader anywhere in the world with new or exclusive information can move the price toward the truth. This implies that insider trading may actually be beneficial, although it is illegal on CFTC regulated exchanges.
5. **Credible resolutions.** This is the most important one. Without it, the first four wouldn't hold. With little chance of an incorrect resolution, the price reflects beliefs about the event, not beliefs about the refereeing process.

### What If Prediction Markets Weren't Efficient?

Efficiency implies that $0.20 contracts resolve Yes about 20% of the time, and the same is true for contracts at every price. Suppose instead that $0.20 contracts resolve Yes 25% of the time. People would buy and hold $0.20 contracts, so demand increases and supply decreases. The price of these contracts rises until it reaches $0.25.<sup class="fn-ref" id="fnref-6"><a href="#fn-6" aria-label="Footnote 6">6</a></sup>

<figure><img src="/images/money-and-banking/prediction-markets/ch-inefficient.svg" alt="Contract market where demand shifts right to D prime and supply shifts left to S prime. The price rises from $0.20 to $0.25 while the quantity stays at Q star."></figure>

If prediction markets are efficient, the price is the best available forecast of the event. To beat it, you need information that the market, made up of millions of people, doesn't have. That means information not known to the public, which could mean insider trading.

### The Evidence

Prediction markets do a good job of predicting outcomes. Research finds that prices closely match how often events occur, and prices become more accurate as the end date gets closer, since more public information creates a more accurate forecast. There is also evidence against perfect efficiency.

- **Favorite-Longshot Bias.** Underdogs (longshots) tend to be overpriced and favorites underpriced, in event contracts and in sports gambling. People like to bet on the underdog, which drives its price up, and the opposite happens with the favorite.
- **Bad-times outcomes are slightly overpriced.** Yes contracts on bad events, like high unemployment or high inflation, are overpriced. People tend to believe bad things are much more likely than they are. These contracts may also serve as insurance against bad times. A risk averse person should bet on bad things happening, since the contract pays out when the bad event happens, making it less painful.
- **Thin Markets** are less accurate. With few traders, a handful of people can drive the price themselves, which makes it hard for the market to be efficient.
- **Errors are concentrated at the extremes.** Contracts priced near $0 and $1 are typically thin, and fees are more likely to make trades unprofitable there.

<figure class="keyed"><img src="/images/money-and-banking/prediction-markets/ch-favorite-longshot.svg" alt="Contract resolution by price. The horizontal axis is the contract price and the vertical axis is the share of contracts that resolve Yes. A dashed gray 45 degree line, marked with a 45 degree angle, shows the efficient price. A key to the right of the graph labels the two lines. The solid line for the actual share sits on the dashed line for most prices, from about $0.20 to $0.80. Below about $0.20 it falls under the dashed line, so cheap contracts are overpriced and happen less often. Above about $0.80 it rises over the dashed line, so expensive contracts are underpriced and happen more often."></figure>

Most contracts resolve Yes about as often as their price implies, so the market is efficient for the vast majority of contracts. However, each of these patterns pushes errors toward the extremes. Traders avoid favorites near $1 and are drawn to longshots near $0; bad events, and very bad events even more so, are rare, so their overpriced contracts sit near $0; and markets near the extremes tend to be thin. On average, contracts near $0 are overpriced and resolve Yes less often than their price suggests, while contracts near $1 are underpriced and resolve Yes more often.

So what is the verdict? Research suggests large prediction markets are at least as accurate as professional forecasters. Prediction markets update every second, so new information is priced in immediately, while professional forecasts only update every few weeks. Small, predictable errors remain, especially in cheap contracts, thin markets, and bad-times outcomes.

## Prediction Markets as a Public Good

Recall that a **Public Good** is both non-rivalrous and non-excludable. In {% include money-and-banking/chapter page="federal-reserve-and-money-supply" %}, we said the benefits of the Fed (employment, price stability, and a well-functioning financial system) are public goods. The forecasts produced by prediction markets are public goods too.

Public goods are typically underprovided, since it is difficult to profit from them. Prediction markets provide forecasts that don't exist anywhere else.

1. When a government shutdown will end
2. Whether tariffs will be imposed or removed
3. Who gets nominated or confirmed to key posts, like the Chair of the Fed

Suppose you spend weeks researching whether the Fed will raise rates and publish your forecast. Others benefit without paying for it, making them **Free Riders** on your work. Since you can't profit from publishing it, few people do this work, so forecasts are underprovided.

Prediction markets solve this problem. You don't publish your research, you trade on it. If you think the Fed is more likely to raise rates than the implied probability ($$b > p$$), you buy Yes, and if you are right, you profit.

<figure><img src="/images/money-and-banking/prediction-markets/ch-research.svg" alt="Contract market where demand shifts right from D to D prime while supply stays the same. The price rises from p star to p prime and the quantity rises from Q star to Q prime."></figure>

Your trades move the price toward your belief. Each trader only tries to profit from their own beliefs and information, but together their trades produce an efficient forecast: the price. No one has to be told to produce it, similar to the invisible hand from {% include money-and-banking/chapter page="classical-economics" %}. The forecast has large positive externalities, since it benefits people who never trade, and those benefits are the public good. So who pays for it? The traders who were wrong. Ignoring fees, these markets are zero-sum, so every dollar earned by a correct trader is a dollar lost by an incorrect one.

Who benefits from accurate forecasts? Everyone.

- **Government shutdowns.** Businesses in DC can plan staffing, and federal workers and contractors can plan their spending around when paychecks resume.
- **Tariffs.** Importers can decide whether to stock up on inventory before prices rise, and consumers can decide whether to make large purchases now or wait.
- **Key appointments.** A forecast of the next Fed Chair tells investors and businesses where interest rates are likely heading before anything is announced, so they can plan their borrowing and investing.

None of these people have to pay or trade to benefit. Prediction markets reduce uncertainty, which is valuable since people are risk averse, and they let people, businesses, and governments make better decisions.

## Insider Trading

**Insider Trading** is trading on important information that is not public, typically obtained through a job or position of trust. Once an insider trades, the price moves and reflects their information too.

Suppose an insider believes an event is almost certain ($$b \approx 1$$) and the price is $0.15.

$$
E[\text{Profit of buying Yes}] = b - p \approx \$1 - \$0.15 = \$0.85
$$

Their expected profit is huge, so they should buy as many Yes contracts as they can. The price rises dramatically to reflect what they know. The insider makes the forecast more accurate, which improves the public good. So should we allow insider trading in prediction markets? First, consider some examples.

### Examples

**The 2025 Nobel Peace Prize.** The eventual winner, María Corina Machado, sat at a 1% to 4% chance for months. About 10 hours before the announcement, a few accounts trading around midnight in Norway pushed her price to $0.73 and made about $90,000. The Nobel Institute confirmed the decision had leaked. The market "knew" the winner hours early, and the price made that information public.

**President Trump's teleprompter operator.** **Mention Markets** are contracts on whether a public speaker (the president, the Chair of the Fed, etc.) says a specific word or phrase, such as "Will the president say 'fake news' during his address?" Gabriel Perez, who operated President Trump's teleprompter, saw draft speeches before they were delivered. From December 2025 to February 2026, he made about $107,500 trading on mention markets about those speeches. Kalshi flagged the trades and referred them to the CFTC, and Perez returned his profits, paid a $65,000 fine, and received a three-year trading ban. Even so, his trades made the prices more accurate.

**The Maduro raid.** In the week before January 3, 2026, a new account bet about $33,000 at long odds that Maduro would be out of power by January 31. The US captured Maduro on January 3, and the account made about $410,000. A special forces soldier involved in planning the operation was charged with commodities fraud, wire fraud, and theft of government information. The price itself can leak secrets, and the cheaper the contract, the bigger the payoff to insiders and the harder secrets are to keep.

### Should Insider Trading Be Legal?

Insider trading in prediction markets is essentially banned in the US.

- The CFTC bans trading on information that was stolen or that you had a duty to keep confidential.
- Government employees cannot trade on nonpublic government information.
- Kalshi and Polymarket ban employees of source agencies and anyone trading on information from their job.

**The case for allowing insider trading:** the whole point of making prediction markets legal is to get accurate forecasts, and insider trading improves forecasts. Insiders produce the most accurate forecast possible, since they are the only ones with the private information needed to beat the market.

**The case against insider trading:**

- **The information isn't theirs.** The employer (the Nobel Committee, the White House, the military) produced the information and allowed the employee to know it, often under an NDA, but not to trade on it. If insiders can profit from it, organizations share less internally and spend excessively on security.
- **Moral hazard.** Once insiders hold a contract, they can change the outcome. A speechwriter who bets on a word can simply write it into the speech, like an athlete betting on their own team to lose. The contract no longer forecasts the event, it causes it.
- **Prices can leak secrets.** Decisions like military operations, court rulings, and Fed decisions are made expecting them to stay secret until they are announced.
- **Adverse selection drives traders out.** Market makers who lose to insiders widen their spreads or leave, and uninformed traders who keep losing leave too. Since the losers fund the forecast, the market becomes thin and less accurate, and it can disappear entirely.

There is a tradeoff between any single forecast being accurate, thanks to insiders, and every other market being accurate. When traders feel they can't beat insiders, they trade less, which leaves less profit for anyone with new information. Every market becomes less accurate, and some disappear.

Prediction markets only work if traders trust them. Trust has been important in many of the markets we have studied. The goldsmiths' IOUs required trust that people could get their gold back. Fiat money works because people trust the government backing it. Classical economics works when people trust financial markets.

## Using Prediction Markets to Hedge

Who trades in prediction markets?

1. **Speculators**, who believe $$b \neq p$$, so $$E[\text{Profit}] > 0$$.
2. **Insiders**, who know more than the market ($$b \neq p$$), so $$E[\text{Profit}] > 0$$.
3. **Hedgers**, who trade even at an expected loss ($$E[\text{Profit}] \leq 0$$).

**Hedging** is taking a position that reduces a risk you already face. You aren't necessarily trying to profit from the trade. You are trying to make your outcome more certain at the expense of potential return.

### Futures Contracts

**Futures Contracts** are agreements to buy or sell a set quantity of something at a set price on a future date. The price is agreed upon today, but the exchange happens later. They are most common in agriculture, for goods like wheat and other grains, and also exist for other commodities, interest rates, and currencies.

Suppose a farmer will harvest 20,000 bushels of wheat in July. The price of wheat in July could be $4.80 or $6.40, so the farmer sells a July futures contract at $5.50 per bushel.

If wheat falls to $4.80,

$$
\begin{aligned}
\text{Revenue from wheat} &= 20{,}000 \times \$4.80 = \$96{,}000 \\
\text{Revenue on futures contract} &= (\$5.50 - \$4.80) \times 20{,}000 = \$14{,}000 \\
\text{Total revenue} &= \$110{,}000
\end{aligned}
$$

If wheat rises to $6.40,

$$
\begin{aligned}
\text{Revenue from wheat} &= 20{,}000 \times \$6.40 = \$128{,}000 \\
\text{Revenue on futures contract} &= (\$5.50 - \$6.40) \times 20{,}000 = -\$18{,}000 \\
\text{Total revenue} &= \$110{,}000
\end{aligned}
$$

The futures contract guarantees the farmer $110,000 no matter what happens. But why hedge if the expected profit is negative? Suppose there is a 60% chance wheat rises to $6.40 and a 40% chance it falls to $4.80.

$$
\begin{aligned}
E[\text{Price}] &= 0.60 \times \$6.40 + 0.40 \times \$4.80 = \$5.76 \\
E[\text{Revenue on futures}] &= (\$5.50 - \$5.76) \times 20{,}000 = -\$5{,}200 \\
E[\text{Revenue without hedging}] &= \$5.76 \times 20{,}000 = \$115{,}200 \\
E[\text{Revenue with hedging}] &= \$5.50 \times 20{,}000 = \$110{,}000
\end{aligned}
$$

The farmer gives up $5,200 of expected revenue to remove $32,000 worth of risk. Why would anyone do this? Because people and businesses are risk averse. Suppose the farmer has $100,000 in loan payments. With revenue of $96,000, they couldn't make the payments. Hedging guarantees they can pay and stay in business. This is the same logic as insurance. Insurance has a negative expected profit for the buyer (otherwise the insurance company couldn't make a profit), but people buy it anyway to prevent a catastrophe.

Futures markets have two problems. First, futures only exist for certain things. What if you want to hedge against a government shutdown or a tariff? Second, futures contracts are large, often with millions of dollars of exposure, which puts them out of reach for small businesses and individuals. Event contracts solve both problems.

### Hedging with Event Contracts

Suppose the farmer uses an event contract instead: "Wheat is below $5.50 per bushel on July 1." The Yes contract trades at $0.40 ($$p = 0.40$$). The farmer is hurt if wheat is low, so they buy $$N$$ Yes contracts.

If wheat falls to $4.80, the Yes contracts pay $1 each. If wheat rises to $6.40, they pay $0.

$$
\begin{aligned}
\text{Revenue if wheat falls} &= \$96{,}000 + N(\$1 - \$0.40) = \$96{,}000 + \$0.60N \\
\text{Revenue if wheat rises} &= \$128{,}000 - N \times \$0.40
\end{aligned}
$$

Choose $$N$$ so revenue is the same either way, removing all uncertainty.

$$
\begin{aligned}
\$96{,}000 + \$0.60N &= \$128{,}000 - \$0.40N \\
\Rightarrow N &= 32{,}000 \text{ contracts} \\
\text{Total revenue} &= \$96{,}000 + \$0.60(32{,}000) = \$128{,}000 - \$0.40(32{,}000) = \$115{,}200
\end{aligned}
$$

Without hedging, the farmer expects $115,200, but revenue could be as low as $96,000. With hedging, revenue is $115,200 with certainty.<sup class="fn-ref" id="fnref-7"><a href="#fn-7" aria-label="Footnote 7">7</a></sup>

**Hedging the weather.** A golf course in Atlanta normally earns $50,000 in April, but a very rainy April keeps golfers home and cuts its revenue to $20,000. No futures contract exists for this, but an event contract does: "Will Atlanta get more than 5 inches of rain in April?" The Yes contract trades at $0.25 ($$p = 0.25$$), and the owner agrees with the market ($$b = 0.25$$).

$$
E[\text{Revenue unhedged}] = 0.25 \times \$20{,}000 + 0.75 \times \$50{,}000 = \$42{,}500
$$

The course is hurt if April is rainy, so the owner buys $$N$$ Yes contracts.

$$
\begin{aligned}
\text{Revenue if rainy} &= \$20{,}000 + N(\$1 - \$0.25) = \$20{,}000 + \$0.75N \\
\text{Revenue if not rainy} &= \$50{,}000 - N \times \$0.25
\end{aligned}
$$

Choose $$N$$ so revenue is the same either way.

$$
\begin{aligned}
\$20{,}000 + \$0.75N &= \$50{,}000 - \$0.25N \\
\Rightarrow N &= 30{,}000 \text{ contracts} \\
\text{Revenue} &= \$50{,}000 - \$0.25(30{,}000) = \$42{,}500
\end{aligned}
$$

The course earns $42,500 no matter the weather. Two takeaways:

1. Buy one contract for every dollar you would lose if the event occurs. The course loses $30,000 in a rainy April, so it buys 30,000 contracts.
2. The contracts cost $$p \times \text{Loss if the event occurs} = 0.25 \times \$30{,}000 = \$7{,}500$$. When your belief matches the market ($$b = p$$), this equals your expected loss without hedging, so hedging removes the risk without lowering expected revenue.

**Hedging a government shutdown.** Consider a small business that works as a federal contractor. It normally earns $70,000 over the next few months, but only $30,000 if the government shuts down. Unlike federal employees, contractors generally don't receive back pay after a shutdown. No futures contract exists for a government shutdown, but an event contract does: "The government shuts down before December 1." The Yes contract is priced at $0.30 ($$p = 0.30$$), but the firm believes a shutdown is less likely than the market does ($$b = 0.25$$).

$$
E[\text{Revenue unhedged}] = 0.25 \times \$30{,}000 + 0.75 \times \$70{,}000 = \$60{,}000
$$

The firm will earn either $30,000 or $70,000. Suppose it buys $$N$$ Yes contracts.

$$
\begin{aligned}
\text{Revenue if shutdown} &= \$30{,}000 + N(\$1 - \$0.30) = \$30{,}000 + \$0.70N \\
\text{Revenue if no shutdown} &= \$70{,}000 - N \times \$0.30
\end{aligned}
$$

Choose $$N$$ so there is no uncertainty.

$$
\begin{aligned}
\$30{,}000 + \$0.70N &= \$70{,}000 - \$0.30N \\
\Rightarrow N &= 40{,}000 \text{ contracts} \\
\text{Revenue} &= \$30{,}000 + \$0.70(40{,}000) = \$58{,}000
\end{aligned}
$$

The firm expects to lose money on the contracts.

$$
E[\text{Profit on contracts}] = (b - p) \times N = (0.25 - 0.30) \times 40{,}000 = -\$2{,}000
$$

Unhedged, the firm expects $60,000 in revenue, but it could earn $30,000 or $70,000. Hedged, it earns $58,000 for certain. The firm gives up $2,000 in expected revenue so that it never earns only $30,000. Again, this is the same logic as insurance: a small certain cost to avoid a large loss.

### Hedging and the Bad-Times Bias

Recall that Yes contracts on bad outcomes are slightly overpriced. Hedging helps explain why. Hedgers buy Yes on bad outcomes regardless of their beliefs $$b$$. Business owners buy "Fed raises rates," and workers buy "Unemployment rises." Hedgers add demand beyond the traders who think $$p \neq b$$, so demand increases and the price rises above the true probability.

<figure><img src="/images/money-and-banking/prediction-markets/ch-hedgers.svg" alt="Low probability contract market where hedgers shift demand right from D to D prime while supply stays the same. The price rises from p star to p prime and the quantity rises from Q star to Q prime."></figure>

### Downsides of Event Contracts

Event contracts are not perfect substitutes for futures contracts.

1. **Payoffs are all or nothing.** An event contract only pays if the event happens. What if the Fed raises rates by 0.25%? A contract on a 0.50% increase only pays as if rates rose 0.25% or more, so you may have to buy multiple contracts at different thresholds. Futures gain value with every cent or percentage point, so there is no need for multiple contracts.
2. **Event contracts cost money up front.** Businesses must pay for the contract today whether or not the event occurs, which makes it more like an insurance premium than a futures contract. Futures contracts cost nothing to enter. Gains and losses are paid as the price moves, not up front.

## Footnotes

<ol class="footnotes-list">
<li id="fn-1">Technically, Polymarket itself is a foreign company and not a DCM, but its US branch, Polymarket US, is a DCM. Going forward, I do not distinguish between Polymarket and Polymarket US. <a href="#fnref-1" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-2">This is most similar to how casinos take a rake of the pot in poker. There the casino also doesn't care who wins since their profits are certain. <a href="#fnref-2" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-3">Market makers know this risk well. Platforms help them absorb it by paying them, through rebates or rewards, for keeping buy and sell orders open, so market making can still be profitable despite adverse selection. <a href="#fnref-3" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-4">As with other assets and derivatives, market makers widen the bid-ask spread when prices are volatile or markets are thin to limit this risk. <a href="#fnref-4" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-5">Above \(e = 0.50\), a Yes contract starts to act like a No contract with a \(1 - e\) chance of resolution error. At \(e = 1\), a Yes contract pays only when the event doesn't occur, so it is effectively a No contract with no chance of error. <a href="#fnref-5" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-6">This inefficiency is information the price isn't reflecting. If it happens often or predictably, that is evidence against the EMH. <a href="#fnref-6" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-7">Hedging costs nothing in expected revenue here because there are no fees and the 60% and 40% chances match the market price (\(p = 0.40\)). In practice, fees always exist, so hedging always costs something. <a href="#fnref-7" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
</ol>

## Key Terms

<div class="key-terms" markdown="1">

**Adverse Selection**: When one side of a transaction has more or better information than the other and selects into the market, hurting the less informed side

**Asymmetric Information**: When one side of a deal or transaction knows more than the other side, typically leading to adverse selection or moral hazard

**Derivatives**: Contracts whose value comes from something else, such as an asset, a price, or an event. Examples include futures, options, and swaps

**Event Contract**: A contract, traded on a designated contract market, that pays $1 if the stated event happens and $0 if it doesn't

**Favorite-Longshot Bias**: The tendency for unlikely outcomes (longshots or underdogs) to be overpriced and likely outcomes (favorites) to be underpriced, common in event contracts and sports gambling

**Free Rider**: Someone who benefits from a good, service, or group effort without paying or contributing their fair share, which often leads to public goods being underprovided

**Futures Contracts**: An agreement to buy or sell a set quantity of something at a set price on a future date, most common in agriculture for goods like wheat and other grains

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
