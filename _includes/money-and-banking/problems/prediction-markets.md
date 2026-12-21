<div class="problem" markdown="1">

**1.** You buy 150 Yes contracts on “Will the unemployment rate rise above 4.5% this year?” at &#36;0.42 each. Kalshi charges the fee below on every trade, rounded up to the nearest cent.

$$
\text{Fee} = 0.07\times\text{Number of Contracts}\times\text{Price}\times(1-\text{Price})
$$

1. How much do you pay in fees?
2. What is the total amount you spend on this trade?
3. A month later, the Yes price has risen to &#36;0.65. To lock in your gain, you buy 150 No contracts at &#36;0.35 each. How much do you spend on this trade, including fees? What is your total profit?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$\text{Fee} = 0.07\times150\times0.42\times(1-0.42) = \$2.5578 \approx \$2.56$$
2. $$150\times\$0.42 + \$2.56 = \$63.00 + \$2.56 = \$65.56$$
3. $$\text{Fee} = 0.07\times150\times0.35\times(1-0.35) = \$2.38875 \approx \$2.39$$

   $$
   150\times\$0.35 + \$2.39 = \$52.50 + \$2.39 = \$54.89
   $$

   You now hold 150 Yes and 150 No contracts, so you receive $$150\times\$1 = \$150$$ no matter what happens.

   $$
   \text{Profit} = \$150 - \$65.56 - \$54.89 = \$29.55
   $$
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**2.** A Yes contract on “Will a hurricane make landfall in Florida in August?” trades at &#36;0.45. You don't own any contracts, and you think there is only a 30% chance a hurricane makes landfall. Assume there are no fees on these contracts.

1. Would you rather buy Yes contracts or sell Yes contracts? Explain.
2. What is your expected profit if you sell 400 Yes contracts?
3. What is your profit if a hurricane makes landfall? What if one does not?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. Sell Yes contracts, since $$b = 0.30 < p = 0.45$$. You think a hurricane is less likely than the market does.
2. $$E[\text{Profit of selling Yes}] = p - b = 0.45 - 0.30 = \$0.15$$ per contract

   $$
   \$0.15\times400 = \$60
   $$
3. You receive $$400\times\$0.45 = \$180$$ today. If a hurricane makes landfall, you pay $$400\times\$1 = \$400$$, so your profit is $$\$180 - \$400 = -\$220$$. If one does not, you pay nothing, so your profit is $$\$180$$.

   $$
   E[\text{Profit}] = 0.30\times(-\$220) + 0.70\times\$180 = -\$66 + \$126 = \$60
   $$
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**3.** A Yes contract on “Will CPI inflation exceed 3% this year?” currently trades at &#36;0.40. You think there is only a 25% chance inflation exceeds 3%. Assume there are no fees on these contracts.

1. Should you buy Yes or No contracts? Explain.
2. What is your expected profit if you buy 200 of these contracts?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. Buy No contracts (at $$\$1 - \$0.40 = \$0.60$$ each), since $$b = 0.25 < p = 0.40$$. You think inflation is less likely to exceed 3% than the market does.
2. $$E[\text{Profit of buying No}] = p - b = 0.40 - 0.25 = \$0.15$$ per contract

   $$
   \$0.15\times200 = \$30
   $$
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**4.** You own 250 No contracts on “Will Congress pass the budget bill by Friday?” that you bought at &#36;0.40 each. After a key vote, the Yes contract now trades at &#36;0.85, so the No contract trades at &#36;0.15. You now think there is a 90% chance the bill passes. Assume there are no fees on these contracts.

1. If you sell all 250 No contracts now, how much do you receive? What is your profit?
2. If you keep the No contracts until the contract resolves, what is your expected profit?
3. Should you sell your No contracts or keep them? Explain.
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$250\times\$0.15 = \$37.50$$

   $$
   \text{Profit} = \$37.50 - 250\times\$0.40 = \$37.50 - \$100 = -\$62.50
   $$
2. Each No contract pays &#36;1 with probability $$1 - b = 0.10$$.

   $$
   E[\text{Profit}] = 250\times(0.10\times\$1) - \$100 = \$25 - \$100 = -\$75
   $$
3. Sell. You lose money either way, but selling loses &#36;62.50 while keeping them loses &#36;75 on average. To you, a No contract is worth only &#36;0.10, but the market will pay &#36;0.15 for it.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**5.** A Yes contract on “Will the S&amp;P 500 finish the year higher than it started?” trades at &#36;0.55. After reading about the economy, you put the odds that the S&amp;P 500 finishes the year higher at about 70%. You have &#36;330 to spend on contracts. Assume there are no fees on these contracts.

1. Does the market think the S&amp;P 500 is more or less likely to finish the year higher than you do? Should you buy Yes or No contracts?
2. How many contracts can you buy with your &#36;330?
3. What is your expected profit on all of the contracts you buy?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. The market implies a 55% chance, so it thinks the S&amp;P 500 is less likely to finish higher than you do. Since $$b = 0.70 > p = 0.55$$, buy Yes contracts.
2. $$\$330 / \$0.55 = 600$$ contracts
3. $$E[\text{Profit}] = (b - p)\times600 = (0.70-0.55)\times600 = \$90$$
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**6.** You bought 300 Yes contracts on “Will the Fed cut interest rates at its next meeting?” at &#36;0.35 each. A week later, the price has risen to &#36;0.60, and you sell all 300 Yes contracts. Kalshi charges the same fee as in the first problem, rounded up to the nearest cent.

1. What is the total amount you spent buying the contracts, including fees?
2. How much do you receive from selling the contracts, after fees?
3. What is your total profit?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$\text{Fee} = 0.07\times300\times0.35\times(1-0.35) = \$4.7775 \approx \$4.78$$

   $$
   300\times\$0.35 + \$4.78 = \$105.00 + \$4.78 = \$109.78
   $$
2. $$\text{Fee} = 0.07\times300\times0.60\times(1-0.60) = \$5.04$$

   $$
   300\times\$0.60 - \$5.04 = \$180.00 - \$5.04 = \$174.96
   $$
3. $$\text{Profit} = \$174.96 - \$109.78 = \$65.18$$
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**7.** A Yes contract on “Will the unemployment rate be above 5% in March?” trades at &#36;0.30, so a No contract trades at &#36;0.70. Assume there are no fees on these contracts.

1. You sell 100 Yes contracts. How much do you receive today? What is your profit if the unemployment rate ends up above 5%? What if it does not?
2. Instead, you buy 100 No contracts. How much do you pay today? What is your profit if the unemployment rate ends up above 5%? What if it does not?
3. Compare your answers. Why are these two trades the same?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. You receive $$100\times\$0.30 = \$30$$ today. If the unemployment rate is above 5%, you pay &#36;100, so your profit is $$\$30 - \$100 = -\$70$$. If it is not, you pay nothing, so your profit is &#36;30.
2. You pay $$100\times\$0.70 = \$70$$ today. If the unemployment rate is above 5%, your No contracts pay &#36;0, so your profit is $$-\$70$$. If it is not, they pay &#36;100, so your profit is $$\$100 - \$70 = \$30$$.
3. The profits are the same in both outcomes. Selling Yes and buying No both pay off when the event doesn't happen, so selling Yes at $$p$$ is the same trade as buying No at $$1 - p$$.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**8.** You own 500 No contracts on “Will the S&amp;P 500 hit a record high this month?” that you bought at &#36;0.50 each. The Yes contract now trades at &#36;0.40, so the No contract trades at &#36;0.60. After new economic data comes out, you now think there is a 55% chance the S&amp;P 500 hits a record high this month. Assume there are no fees on these contracts.

1. What is your profit if you sell all 500 No contracts now?
2. What is your expected profit if you keep them until the contract resolves?
3. Should you sell or keep your No contracts? Selling No works like which trade involving Yes contracts? Explain.
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$\text{Profit} = 500\times(\$0.60 - \$0.50) = \$50$$
2. Each No contract pays &#36;1 with probability $$1 - b = 0.45$$.

   $$
   E[\text{Profit}] = 500\times(0.45\times\$1 - \$0.50) = -\$25
   $$
3. Sell. To you, a No contract is worth &#36;0.45, but the market will pay &#36;0.60 for it. Selling No works like buying Yes: both pay off when the S&amp;P 500 hits a record high. Since $$b = 0.55 > p = 0.40$$, you think the Yes contract is underpriced, so you want to be on the Yes side.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**9.** A prediction market offers a Yes contract on “Will the national average gas price be above &#36;4 per gallon on July 1?” In May, the world's major oil-producing countries announce they will sharply increase how much oil they produce over the summer.

1. Illustrate this market and show how the announcement affects the market.
2. What happens to the implied probability of the contract?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. More oil production lowers gas prices, so gas above &#36;4 becomes less likely. Fewer traders think the contract is underpriced, so demand decreases. More traders think it is overpriced, so supply increases.

   <figure><img src="/images/money-and-banking/prediction-markets/a9a-fig1.svg" alt="Supply and demand graph for the Yes contract on gas above 4 dollars. Demand shifts left from D to D prime and supply shifts right from S to S prime, so the price falls from p star to p prime."></figure>
2. The price, and thus the implied probability, decreases
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**10.** Consider the market for Yes contracts on “Will the unemployment rate be above 5% at the end of the year?” Congress passes a law raising the federal minimum wage well above what most low-skill workers currently earn.

1. How does the new law affect the labor market? How does this change traders' beliefs about the unemployment rate?
2. Draw the supply and demand graph for this Yes contract and show how the law affects this market.
3. What happens to the price and quantity traded of the Yes contract?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. The minimum wage is a price floor above the market wage. Firms hire fewer workers while more people want to work, creating a surplus of labor (unemployment). Traders believe the unemployment rate is more likely to end the year above 5% ($$b$$ increases).
2. More traders think the contract is underpriced, so demand increases. Fewer traders think it is overpriced, so supply decreases.

   <figure><img src="/images/money-and-banking/prediction-markets/a10b-fig2.svg" alt="Supply and demand graph for the Yes contract on unemployment above 5 percent. Demand shifts right from D to D prime and supply shifts left from S to S prime, so the price rises from p star to p prime."></figure>
3. The price increases. The change in quantity is ambiguous due to the law of concurrent shifts.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**11.** Consider the market for Yes contracts on “Will CPI inflation exceed 4% this year?” Congress passes a large spending bill that sends checks to most households.

1. Illustrate this market and show how the spending bill affects it. Explain.
2. What happens to the price of the Yes contract?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. The checks increase consumption, so AD shifts right and the price level rises. Inflation above 4% becomes more likely ($$b$$ increases). More traders think the contract is underpriced, so demand increases. Fewer traders think it is overpriced, so supply decreases.

   <figure><img src="/images/money-and-banking/prediction-markets/a11a-fig3.svg" alt="Supply and demand graph for the Yes contract on CPI inflation above 4 percent. Demand shifts right from D to D prime and supply shifts left from S to S prime, so the price rises from p star to p prime."></figure>
2. The price, and thus the implied probability, increases
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**12.** Consider the market for Yes contracts on “Will the Fed cut interest rates at its next meeting?” The morning before the meeting, a jobs report shows the unemployment rate jumped far more than expected.

1. How does this news change traders' beliefs about the Fed cutting rates?
2. Draw the supply and demand graph for this Yes contract and show how this news affects this market.
3. What happens to the price and implied probability of the Yes contract? What happens to the quantity traded?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. Higher unemployment makes it more likely the Fed engages in expansionary monetary policy, so traders believe a rate cut is more likely ($$b$$ increases)
2. More traders think the contract is underpriced, so demand increases. Fewer traders think it is overpriced, so supply decreases.

   <figure><img src="/images/money-and-banking/prediction-markets/a12b-fig4.svg" alt="Supply and demand graph for the Yes contract on a Fed rate cut. Demand shifts right from D to D prime and supply shifts left from S to S prime, so the price rises from p star to p prime."></figure>
3. The price and implied probability increase. The change in quantity is ambiguous due to the law of concurrent shifts.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**13.** The government reports that the economy shrank last quarter, far worse than expected. Consider two markets: Yes contracts on “Will the economy enter a recession this year?” and Yes contracts on “Will the Fed raise interest rates at its next meeting?”

1. Graph how the report affects each market.
2. Why does the same news raise the price of one Yes contract and lower the price of the other?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. Recession contract: traders believe a recession is more likely ($$b$$ increases), so demand increases and supply decreases.

   <figure><img src="/images/money-and-banking/prediction-markets/a13a-fig5.svg" alt="Supply and demand graph for the Yes contract on a recession. Demand shifts right from D to D prime and supply shifts left from S to S prime, so the price rises from p star to p prime."></figure>

   Fed contract: traders believe a rate hike is less likely ($$b$$ decreases), so demand decreases and supply increases.

   <figure><img src="/images/money-and-banking/prediction-markets/a13a-fig6.svg" alt="Supply and demand graph for the Yes contract on a Fed rate hike. Demand shifts left from D to D prime and supply shifts right from S to S prime, so the price falls from p star to p prime."></figure>
2. A shrinking economy makes a recession more likely. It also makes the Fed more likely to engage in expansionary monetary policy (lowering rates) rather than raising them. The news raises $$b$$ for the recession contract and lowers $$b$$ for the rate hike contract.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**14.** A prediction market offers a Yes contract on “Will the economy enter a recession next year?” This week, the interest rate on 3-month Treasury bills rose above the interest rate on 10-year Treasury bonds.

1. What happened to the yield curve? How does this change traders' beliefs about a recession?
2. Graph how this affects the market for this Yes contract. What happens to the implied probability?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. The yield curve inverted. An inverted yield curve has preceded nearly every recession, so traders believe a recession is more likely ($$b$$ increases).
2. More traders think the contract is underpriced, so demand increases. Fewer traders think it is overpriced, so supply decreases. The implied probability increases.

   <figure><img src="/images/money-and-banking/prediction-markets/a14b-fig7.svg" alt="Supply and demand graph for the Yes contract on a recession next year. Demand shifts right from D to D prime and supply shifts left from S to S prime, so the price rises from p star to p prime."></figure>
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**15.** Consider the market for Yes contracts on “Will General Motors' stock finish the month higher than it started?” Today, S&amp;P announces that General Motors will be removed from the S&amp;P 500 next week.

1. How will index funds that track the S&amp;P 500 respond to this announcement? How does this change traders' beliefs about General Motors' stock price?
2. Graph how the announcement affects the market for this Yes contract.
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. Index funds must hold every stock in the S&amp;P 500 in proportion to its size, so they will all sell their General Motors shares. This selling pushes General Motors' stock price down, so traders believe it is less likely to finish the month higher ($$b$$ decreases).
2. Fewer traders think the contract is underpriced, so demand decreases. More traders think it is overpriced, so supply increases.

   <figure><img src="/images/money-and-banking/prediction-markets/a15b-fig8.svg" alt="Supply and demand graph for the Yes contract on General Motors' stock finishing the month higher. Demand shifts left from D to D prime and supply shifts right from S to S prime, so the price falls from p star to p prime."></figure>
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**16.** A Yes contract on “Will AMD's stock close higher on Friday than it did on Monday?” trades at &#36;0.55. On Wednesday, AMD reports quarterly profits equal to what analysts had predicted.

1. Graph how the profit report affects the market for this Yes contract. Explain.
2. Right after the report, a trader buys Yes contracts because AMD “had a good quarter.” Should he expect to profit? Explain.
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. The profits were what analysts expected, so the report contains no new information. The &#36;0.55 price already reflected those expected profits. Beliefs ($$b$$) do not change, so neither curve shifts and the price stays at &#36;0.55.

   <figure><img src="/images/money-and-banking/prediction-markets/a16a-fig9.svg" alt="Supply and demand graph for the Yes contract on AMD's stock. Neither curve shifts, so the price stays at p star equals 55 cents."></figure>
2. No. A good quarter was already expected and priced in, so $$b = p$$ and $$E[\text{Profit}] = b - p = \$0$$. Like the stock market, you cannot beat an efficient market by trading on public information.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**17.** A researcher studies thousands of past prediction market contracts and finds that Yes contracts trading at &#36;0.10 end up resolving Yes only 5% of the time.

1. Are these contracts overpriced or underpriced? Explain.
2. Suppose traders learn about this research. How would they change their trading of these contracts? Graph how this affects the market for a &#36;0.10 contract.
3. If prediction markets were efficient, what price should these contracts trade at?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. Overpriced. They cost &#36;0.10 but only pay out &#36;0.05 on average.

   $$
   E[\textit{Profit of buying Yes}] = 0.05 - 0.10 = -\$0.05
   $$
2. Traders would buy No contracts instead of Yes contracts. Demand decreases and supply increases, so the price falls from $$p^* = \$0.10$$ toward $$p' = \$0.05$$.

   <figure><img src="/images/money-and-banking/prediction-markets/a17b-fig10.svg" alt="Supply and demand graph for a Yes contract priced at 10 cents. Demand shifts left from D to D prime and supply shifts right from S to S prime, so the price falls from 10 cents to 5 cents."></figure>
3. &#36;0.05, so that the price matches how often the contracts resolve Yes
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**18.** Market makers for the Yes contract on “Will the unemployment rate rise above 5% this month?” are willing to buy Yes at &#36;0.47 and sell Yes at &#36;0.49. Assume there are no fees on these contracts.

1. If you want to buy Yes contracts right now, what price do you pay? If you want to sell Yes contracts, what price do you receive?
2. If the market makers buy 1,000 Yes contracts and sell 1,000 Yes contracts at these prices, how much do they earn?
3. A jobs report comes out much worse than expected, and traders now believe there is a 60% chance the unemployment rate rises above 5%. Before the market makers update their prices, traders rush to buy Yes. What is the market makers' expected profit per Yes contract they sell after the news comes out?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. You pay the ask price of &#36;0.49 to buy and receive the bid price of &#36;0.47 to sell
2. The market makers earn the &#36;0.02 spread on each pair of trades

   $$
   (\$0.49 - \$0.47)\times1{,}000 = \$20
   $$
3. The market makers sell each Yes contract for &#36;0.49, but it is now worth &#36;0.60

   $$
   E[\text{Profit of selling Yes}] = p - b = 0.49 - 0.60 = -\$0.11 \textit{ per contract}
   $$
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**19.** A prediction market offers a Yes contract on “Will the incumbent win this year's U.S. Senate race?” which trades at &#36;0.60. The contract resolves based on the Associated Press's race call on election night. Because the race is expected to be very close, there is a 10% chance that a later recount reverses the result after the contract has already resolved. Assume there are no fees on these contracts.

1. What is the most you should be willing to pay for one Yes contract?
2. If you buy 500 Yes contracts at the current price, how much do you expect to gain or lose?
3. If the contract were certain to resolve correctly, what would your expected profit on those 500 contracts be? Why does the possibility of an incorrect resolution change your answer?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. With no belief given, $$b = p = 0.60$$

   $$
   \begin{aligned}
   E[\textit{Payoff of Yes}] &= b(1-e)\times\$1 + (1-b)e\times\$1 \\
               &= 0.60(1-0.10)\times\$1 + (1-0.60)0.10\times\$1 \\
               &= \$0.54 + \$0.04 = \$0.58 < \$0.60
   \end{aligned}
   $$

   You should be willing to pay at most &#36;0.58
2. $$(\$0.58 - \$0.60)\times500 = -\$10$$, an expected loss of &#36;10
3. $$(\$0.60 - \$0.60)\times500 = \$0$$. The chance of an incorrect resolution pulls the expected payout toward &#36;0.50, below the &#36;0.60 price.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**20.** A Yes contract on “Will the high temperature in Atlanta exceed 95 degrees on July 4?” trades at &#36;0.75. You believe there is an 80% chance the temperature exceeds 95 degrees, but you also think there is a 5% chance the contract resolves incorrectly. Assume there are no fees on these contracts.

1. What is your expected profit per Yes contract?
2. What would your expected profit per contract be if there were no chance of an incorrect resolution?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. The expected profit is &#36;0.02 per Yes contract

   $$
   \begin{aligned}
   E[\textit{Payoff of Yes}] &= 0.80(1-0.05)\times\$1 + (1-0.80)0.05\times\$1 \\
               &= \$0.76 + \$0.01 = \$0.77
   \end{aligned}
   $$

   $$
   E[\text{Profit}] = \$0.77 - \$0.75 = \$0.02 \textit{ per contract}
   $$
2. $$E[\text{Profit}] = b - p = 0.80 - 0.75 = \$0.05$$ per contract
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**21.** On Polymarket, a proposer resolves a contract as Yes. You believe the proposal is wrong, and you are 75% sure. The proposal is in its second round, so if you dispute by posting a &#36;750 bond, the question goes to a vote of UMA token holders. Assume the voters will decide correctly.

1. If you dispute and the voters side with you, how much do you receive from the bonds in total?
2. If you dispute and the voters side against you, how much do you lose?
3. What is your expected profit from disputing?
4. How sure must you be that the proposal is wrong for disputing to be profitable? Why does Polymarket design the bonds this way?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. You get your &#36;750 bond back plus half of the proposer's bond: $$\$750 + \$375 = \$1{,}125$$, a profit of &#36;375
2. You forfeit your &#36;750 bond
3. $$E[\text{Profit}] = 0.75\times\$375 - 0.25\times\$750 = \$281.25 - \$187.50 = \$93.75$$
4. Disputing is profitable when the expected gain exceeds the expected loss. Let $$x$$ be the probability you are right:

   $$
   x\times\$375 = (1-x)\times\$750 \Rightarrow x = \tfrac{2}{3}
   $$

   You must be more than about 67% sure. Winning pays only half of what losing costs, so people only dispute when they are confident, which discourages frivolous disputes.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**22.** You own 1,000 Yes contracts that you bought at &#36;0.30 each. After the end date, a proposer resolves the contract as No in its second proposal round. You are 90% sure the event happened and the contract should resolve Yes. You are deciding whether to dispute. If you do, assume the voters resolve the dispute correctly and the contracts carry no fees.

1. If you do not dispute, what is your profit on the contracts?
2. What is your expected profit on the bond if you dispute?
3. What is your expected total profit, including the contracts, if you dispute?
4. Suppose you were only 50% sure the event happened. Should you still dispute? Why does owning contracts change your incentive to dispute?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. The contract resolves No, so the contracts pay &#36;0: $$\text{Profit} = \$0 - 1{,}000\times\$0.30 = -\$300$$
2. $$E[\textit{Profit on bond}] = 0.90\times\$375 - 0.10\times\$750 = \$337.50 - \$75 = \$262.50$$
3. If you win, the contracts pay $$1{,}000\times\$1 = \$1{,}000$$:

   $$
   \begin{aligned}
   E[\textit{Total profit}] &= 0.90(\$1{,}000 + \$375) + 0.10(-\$750) - \$300 \\
               &= \$1{,}237.50 - \$75 - \$300 = \$862.50
   \end{aligned}
   $$
4. On the bond alone, $$0.50\times\$375 - 0.50\times\$750 = -\$187.50$$, so a trader with no position would not dispute. With the contracts:

   $$
   E[\textit{Total profit}] = 0.50(\$1{,}000 + \$375) + 0.50(-\$750) - \$300 = \$12.50 > -\$300
   $$

   Yes, you should still dispute. Traders with large positions gain far more from a favorable resolution than the bond, so they will dispute (or vote) even when they are unsure the outcome was wrong. This is why large positions make manipulation possible.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**23.** You own 2,000 Yes contracts that you bought at &#36;0.45 each. After the end date, a proposer resolves the contract as No in its second proposal round. You are 60% sure the event happened and the contract should resolve Yes. If you dispute, assume the voters resolve the dispute correctly and the contracts carry no fees.

1. What is your expected profit on the bond alone if you dispute? Would someone who does not own any contracts dispute?
2. If you do not dispute, what is your profit on the contracts?
3. What is your expected total profit, including the contracts, if you dispute?
4. Should you dispute? Explain.
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$E[\textit{Profit on bond}] = 0.60\times\$375 - 0.40\times\$750 = \$225 - \$300 = -\$75$$. Someone with no contracts would not dispute, since you must be more than about 67% sure for the bond alone to be profitable.
2. The contract resolves No, so the contracts pay &#36;0: $$\text{Profit} = \$0 - 2{,}000\times\$0.45 = -\$900$$
3. If you win, the contracts pay $$2{,}000\times\$1 = \$2{,}000$$:

   $$
   \begin{aligned}
   E[\textit{Total profit}] &= 0.60(\$2{,}000 + \$375) + 0.40(-\$750) - \$900 \\
               &= \$1{,}425 - \$300 - \$900 = \$225
   \end{aligned}
   $$
4. Yes. Disputing gives an expected profit of &#36;225 compared to a certain loss of &#36;900 without disputing. The bond loses money on its own, but the chance of winning &#36;2,000 on the contracts makes it worth the risk.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**24.** A small business imports furniture to sell in its store. If no new tariff is placed on the furniture it imports, the business earns &#36;80,000 in revenue this year. If a new tariff is imposed, its costs rise and it earns only &#36;20,000. A prediction market offers a Yes contract that pays &#36;1 if the new tariff is imposed by the end of the year, which is currently priced at &#36;0.35. Assume there are no fees on these contracts.

1. What is the business's expected revenue if it does not hedge?
2. How many Yes contracts should the business buy if they want to hedge?
3. What revenue does the business guarantee by hedging?
4. How does the guaranteed revenue compare to the expected revenue without hedging? Why?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$E[\textit{Revenue}] = 0.35\times\$20{,}000 + 0.65\times\$80{,}000 = \$7{,}000 + \$52{,}000 = \$59{,}000$$
2. One contract for every dollar between the good and bad outcomes: $$\$80{,}000 - \$20{,}000 = \$60{,}000 \Rightarrow N = 60{,}000$$ contracts

   $$
   \begin{aligned}
   \textit{Revenue if tariff} &= \$20{,}000 + 60{,}000(\$1 - \$0.35) = \$59{,}000 \\
               \textit{Revenue if no tariff} &= \$80{,}000 - 60{,}000\times\$0.35 = \$59{,}000
   \end{aligned}
   $$
3. &#36;59,000 no matter what
4. They are equal. Since $$b = p$$, the expected profit on the contracts is &#36;0, so hedging removes the uncertainty without changing expected revenue. Note: expected revenue from contracts would be negative if we included fees, but the business may still decide to hedge to mitigate risk.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**25.** A toy retailer imports most of its holiday inventory by ship. If dockworkers go on strike before November, the retailer will have to fly its inventory in instead, adding &#36;15,000 to its shipping costs. Traders in a prediction market currently put the chance of a strike before November at 40%, and the market offers a Yes contract that pays &#36;1 if the strike happens. Assume there are no fees on these contracts.

1. On average, how much should the retailer expect the possibility of a strike to cost it?
2. Explain how the retailer can use the prediction market to protect itself. How many Yes contracts does it need to do this?
3. Find the retailer's total cost, including the contracts, if the strike happens and if it does not.
4. Is the retailer worse off on average by hedging? Explain.
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$E[\textit{Cost}] = 0.40\times\$15{,}000 = \$6{,}000$$
2. Buy Yes contracts on the strike. Suppose the retailer buys $$N$$ contracts at &#36;0.40 each:

   $$
   \begin{aligned}
   \textit{Total cost if strike} &= \$15{,}000 + \$0.40N - N\times\$1 = \$15{,}000 - \$0.60N \\
               \textit{Total cost if no strike} &= \$0.40N
   \end{aligned}
   $$

   Choose $$N$$ so the total cost is the same either way

   $$
   \$15{,}000 - \$0.60N = \$0.40N
   $$

   $$
   \Rightarrow N = 15{,}000 \textit{ contracts}
   $$
3. $$
   \begin{aligned}
   \textit{Total cost if strike} &= \$15{,}000 + \$6{,}000 - \$15{,}000 = \$6{,}000 \\
               \textit{Total cost if no strike} &= \$6{,}000
   \end{aligned}
   $$
4. No. The certain cost of &#36;6,000 equals the expected cost without hedging, but the retailer never has to pay &#36;15,000.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**26.** An outdoor concert promoter earns &#36;50,000 in revenue if it does not rain on the day of the concert. If it rains, the promoter must issue refunds and earns only &#36;10,000. A prediction market offers a Yes contract that pays &#36;1 if it rains in the city on the day of the concert, which is priced at &#36;0.30. The promoter believes there is a 25% chance of rain. Assume there are no fees on these contracts.

1. What is the promoter's expected revenue if they do not hedge?
2. How many Yes contracts should the promoter buy if they decide to hedge?
3. What revenue does the promoter guarantee by hedging?
4. What is the promoter's expected profit on the contracts? Why would the promoter hedge anyway?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. $$E[\textit{Revenue}] = 0.25\times\$10{,}000 + 0.75\times\$50{,}000 = \$2{,}500 + \$37{,}500 = \$40{,}000$$
2. $$\$50{,}000 - \$10{,}000 = \$40{,}000 \Rightarrow N = 40{,}000$$ contracts
3. $$
   \begin{aligned}
   \textit{Revenue if rain} &= \$10{,}000 + 40{,}000(\$1 - \$0.30) = \$38{,}000 \\
               \textit{Revenue if no rain} &= \$50{,}000 - 40{,}000\times\$0.30 = \$38{,}000
   \end{aligned}
   $$
4. $$E[\textit{Profit on contracts}] = (b - p)\times N = (0.25 - 0.30)\times40{,}000 = -\$2{,}000$$. The promoter is risk averse: it gives up &#36;2,000 in expected revenue to guarantee &#36;38,000 rather than risk earning only &#36;10,000.
{: .parts}

</div>
</details>
</div>

<div class="problem" markdown="1">

**27.** A hotel on the Gulf Coast normally earns &#36;60,000 during the first week of September, but it loses &#36;24,000 of that if a hurricane makes landfall nearby. A prediction market offers a Yes contract that pays &#36;1 if a hurricane makes landfall nearby that week, and it currently trades at &#36;0.20. The hotel's manager thinks there is a 15% chance that a hurricane hits. Assume there are no fees on these contracts.

1. If the hotel does nothing, how much revenue should it expect to earn that week?
2. How many Yes contracts does the hotel need to remove all uncertainty about its revenue?
3. How much will the hotel spend on these contracts today?
4. Show the hotel's revenue if a hurricane hits and if one does not.
5. How much expected revenue is the hotel giving up to lock in its revenue?
6. From the hotel manager's point of view, is this Yes contract overpriced or underpriced? Why might it trade at this price?
{: .parts}

<details class="answer-toggle" markdown="1">
<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>
<div class="answer" markdown="1">

1. Revenue is &#36;60,000 with no hurricane and $$\$60{,}000 - \$24{,}000 = \$36{,}000$$ with one

   $$
   E[\textit{Revenue}] = 0.85\times\$60{,}000 + 0.15\times\$36{,}000 = \$51{,}000 + \$5{,}400 = \$56{,}400
   $$
2. The hotel is hurt if a hurricane hits, so it buys Yes contracts at &#36;0.20 each. Suppose the hotel buys $$N$$ Yes contracts:

   $$
   \begin{aligned}
   \textit{Revenue if hurricane} &= \$36{,}000 + N(\$1 - \$0.20) = \$36{,}000 + \$0.80N \\
               \textit{Revenue if no hurricane} &= \$60{,}000 - \$0.20N
   \end{aligned}
   $$

   Choose $$N$$ so revenue is the same either way

   $$
   \$36{,}000 + \$0.80N = \$60{,}000 - \$0.20N
   $$

   $$
   \Rightarrow N = 24{,}000 \textit{ contracts}
   $$
3. $$24{,}000\times\$0.20 = \$4{,}800$$
4. $$
   \begin{aligned}
   \textit{Revenue if hurricane} &= \$36{,}000 + 24{,}000(\$1 - \$0.20) = \$55{,}200 \\
               \textit{Revenue if no hurricane} &= \$60{,}000 - 24{,}000\times\$0.20 = \$55{,}200
   \end{aligned}
   $$
5. $$\$56{,}400 - \$55{,}200 = \$1{,}200$$. Equivalently, the hotel believes a hurricane has a 15% chance while the Yes contract prices it at 20%, so $$E[\textit{Profit on contracts}] = (0.15 - 0.20)\times24{,}000 = -\$1{,}200$$.
6. Overpriced, since $$b = 0.15 < p = 0.20$$. Businesses that lose money if a hurricane hits, like this hotel, buy Yes contracts to hedge regardless of their beliefs. This adds demand beyond the traders who are trying to make a profit (i.e. those with $$b \neq p$$), pushing the price above the true probability. Even traders trying to make a profit may overprice this contract. People tend to believe bad events are more likely than they are (bad-times bias), and at &#36;0.20 the contract is a longshot, which traders tend to overpay for (favorite-longshot bias). This is why Yes contracts on bad outcomes tend to be slightly overpriced.
{: .parts}

</div>
</details>
</div>
