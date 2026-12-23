---
title: "Yield Curve"
permalink: /money-and-banking/yield-curve/
---

{% include money-and-banking/toc %}

Everything in this chapter builds to the yield curve, one of the most important graphs in finance. It shows where people expect interest rates to go, and it has come before every recession in decades, making it a potential warning sign of the next one.

## Interest Rate Drivers

Three things drive the interest rate, or yield, on a bond.

1. **Default risk.** The less likely a borrower is to pay back the bond, the higher the interest rate they must pay.
2. **Tax status.** Municipal bonds can pay lower interest rates because their interest isn't taxed. With a 20% income tax, a 2.4% municipal bond is worth the same to an investor as a 3% corporate bond.
3. **Term structure.** The term structure of a bond is how long it has until it matures. A 30-year bond has 30 years until maturity, and a 1-year bond has 1 year.

The rest of this chapter is about term structure. We know three things about it.

1. **Interest rates on bonds of different lengths move together.** If a 10-year bond pays 4%, a 30-year bond probably pays something close, such as 4.5%. The 30-year bond covers the same 10 years as the 10-year bond, and inflation and interest rate risk affect both. If 10-year bonds become riskier, a third of the 30-year bond's life became riskier too.

2. **Yields on short-term bonds are more volatile.** Usually volatility and risk mean the same thing, but not here. A 30-year bond can be very risky, yet its price rarely changes much. Short-term bond prices change a lot. Suppose you buy a 1-year bond and a 10-year bond, and then inflation jumps for 6 months before going back to normal. Both prices fall, since future payments are now worth less. The 1-year bond is hit much harder, because higher inflation covers half of its life but only a twentieth of the 10-year bond's life. The longer the bond, the more time unexpected events have to wash out. A war, a pandemic, an election or a recession that starts today will likely affect a 1-year bond's entire life, but will likely be long gone 30 years from now. For example, when a recession hits and the Fed lowers interest rates, all bond prices rise, but short-term bond prices rise much more.

3. **Long-term bonds tend to pay higher yields.** The next two sections explain why.

## Expectations Hypothesis

We write the interest rate on a bond as $$i_{n,t}$$, where $$n$$ is the number of years until the bond matures and $$t$$ is the year it is bought. So $$i_{1,t}$$ is the interest rate on a 1-year bond this year, $$i_{1,t+1}$$ is the interest rate on a 1-year bond next year, and $$i_{2,t}$$ is the interest rate on a 2-year bond this year.

Suppose we knew exactly what interest rates will be in the future.

$$
i_{1,t} = 5\% \qquad i_{1,t+1} = 7\% \qquad i_{2,t} = 4\%
$$

If you want to invest for two years, you have two options.

1. Buy a 2-year bond this year at 4% a year.
2. Buy a 1-year bond this year at 5%, then another 1-year bond next year at 7%, for an average of 6% a year.

Everyone would choose option 2. Demand for 1-year bonds increases, so their price rises and their interest rate falls. Demand for 2-year bonds decreases, so their price falls and their interest rate rises.

<figure class="wide"><img src="/images/money-and-banking/yield-curve/ch-expectations-markets.svg" alt="Two bond markets. In the 1-year bond market, demand shifts right to D prime, so the price rises from P star to P prime and quantity rises from Q star to Q prime. In the 2-year bond market, demand shifts left to D prime, so the price falls from P star to P prime and quantity falls from Q star to Q prime."></figure>

This continues until neither option is better, resulting in the situation below.

$$
i_{1,t} = 4\% \qquad i_{1,t+1} = 6\% \qquad i_{2,t} = 5\%
$$

Two 1-year bonds now average 5% a year, the same as the 2-year bond. The **Expectations Hypothesis** says this is always the case if everyone knows future interest rates: a 30-year bond returns the same as 30 1-year bonds bought one after another. There is no free lunch and no benefit to choosing short-term or long-term bonds.

This means today's interest rates tell us what the market expects interest rates to be in the future. Suppose 1-year interest rates will be the following.

$$
i_{1,t} = 6\% \qquad i_{1,t+1} = 4\% \qquad i_{1,t+2} = 2\%
$$

Then 2-year bonds must pay the average of the two 1-year bonds they cover. A 2-year bond bought this year covers this year and next year, and a 2-year bond bought next year covers next year and the year after.

$$
\begin{aligned}
i_{2,t} &= \frac{i_{1,t} + i_{1,t+1}}{2} = \frac{6\% + 4\%}{2} = 5\%\\[1ex]
i_{2,t+1} &= \frac{i_{1,t+1} + i_{1,t+2}}{2} = \frac{4\% + 2\%}{2} = 3\%
\end{aligned}
$$

Turn this around. If today we see $$i_{1,t} = 6\%$$ and $$i_{2,t} = 5\%$$, we can solve for the interest rate the market expects on 1-year bonds next year.

$$
\begin{aligned}
i_{2,t} &= \frac{i_{1,t} + i_{1,t+1}}{2}\\[1ex]
5\% &= \frac{6\% + i_{1,t+1}}{2}\\[1ex]
i_{1,t+1} &= 4\%
\end{aligned}
$$

In reality, long-term bonds usually pay more than the expectations hypothesis predicts. Suppose 1-year interest rates are expected to stay at 3%.

$$
i_{1,t} = 3\% \qquad i_{1,t+1} = 3\% \qquad i_{1,t+2} = 3\%
$$

The expectations hypothesis says $$i_{3,t} = 3\%$$, but in reality a 3-year bond pays more, maybe 4%. For reasons we explore next, investors prefer short-term bonds and must be paid extra to hold long-term ones.

## Term-Structure Premiums

Long-term bonds almost always pay higher interest rates than short-term bonds because they carry more of each of the three risks from {% include money-and-banking/chapter page="federal-funds-market" %}.

1. **Default risk.** Any bad event that makes repayment less likely, from a war to a bankruptcy, is more likely to happen over 30 years than over 1 year.
2. **Inflation risk.** Higher inflation is good for the borrower and bad for the lender, who is paid back in money that is worth less. No one knows what inflation will be decades from now, and people are risk averse, so lenders must be paid for that uncertainty. Short-term bonds are more volatile, but long-term bonds are exposed to more risk.
3. **Interest rate risk.** If interest rates rise, the lender is stuck earning the old, lower rate when it could have earned more. If interest rates fall, the lender comes out ahead. Since people are risk averse, they care more about the bad outcome than the good one, and they must be paid for the uncertainty.

The extra interest on long-term bonds is often called a liquidity premium, for waiting longer to be paid back. But waiting is only costly because of these risks, so the liquidity premium is really a risk premium that is tied to the term structure.

## Yield Curve

A **Yield Curve** graphs the interest rates on bonds against their time to maturity. It is usually drawn for government bonds, which have the same default risk and tax status, so the only difference between them is term structure.

<figure><img src="/images/money-and-banking/yield-curve/ch-yc.svg" alt="An upward sloping yield curve. The yield is 2.5% on a bond with 1 year to maturity and rises, flattening out, to 4.5% on a bond with 30 years to maturity."></figure>

The x-axis is the time to maturity, not the original length of the bond. A 30-year bond with 1 year left is equivalent to a 1-year bond for an investor or borrower.

The whole curve shows interest rates today. Here you can buy a bond with 1 year to maturity that yields 2.5%, or a bond with 30 years to maturity that yields 4.5%. It does not mean 1-year bonds will yield 4.5% in 30 years.

### Yield Curve and Expectations

The yield curve combines two things: what people expect interest rates to be in the future, and the risk premium. We draw the expectations as a dashed line. For each time to maturity, it shows the average of the yields people expect on 1-year bonds over that many years. According to the expectations hypothesis, this average is what a bond issued today would yield if it had no risk. Thus the gap between the yield curve and the expectations line is the risk premium. There are three possibilities for the relationship between the yield curve and the expectations line.

1. **People expect interest rates to stay the same.** No one knows what interest rates will be, so a reasonable guess is that they stay about where they are. If $$i_{1,t} = 3.5\%$$, people expect 1-year bonds to keep yielding 3.5%. The expectations hypothesis then says every bond should yield 3.5%, but the risk premium makes the yield curve slope upward, since risk grows with time to maturity.

<figure><img src="/images/money-and-banking/yield-curve/ch-yc-constant.svg" alt="A yield curve that rises from 3.5% at 1 year to 5.5% at 30 years, above a flat dashed expectations line at 3.5%. An arrow between them at the long end is labeled risk premium."></figure>

The risk premium can change. If the Fed announces that it will keep interest rates stable in order to keep inflation steady, uncertainty falls, the risk premium shrinks, and the yield curve flattens.

<figure><img src="/images/money-and-banking/yield-curve/ch-yc-premium.svg" alt="The flat expectations line stays at 3.5%. The yield curve YC rises to 5.5% at 30 years, and the new yield curve YC prime, with a smaller risk premium, rises only to 4.5%."></figure>

2. **People expect interest rates to rise.** If people expect 1-year bonds to yield more each year, the expectations line slopes upward, and the risk premium makes the yield curve slope upward even more.
{: start="2"}

<figure><img src="/images/money-and-banking/yield-curve/ch-yc-rising.svg" alt="The dashed expectations line rises from 3.5% at 1 year to 5.0% at 30 years. The yield curve rises from 3.5% to 6.5%, above the expectations line."></figure>

3. **People expect interest rates to fall.** This is common. When people expect interest rates to fall only a little, the risk premium keeps the yield curve flat or upward sloping, so it is hard to tell from the yield curve alone whether people expect interest rates to fall or the risk premium is just small.
{: start="3"}

<figure><img src="/images/money-and-banking/yield-curve/ch-yc-falling.svg" alt="The dashed expectations line falls from 3.5% at 1 year to 2.5% at 30 years. The yield curve stays flat at 3.5%, since the risk premium offsets the expected fall in interest rates."></figure>

This is why the yield curve slopes upward most of the time: people expect interest rates to rise or stay the same, and even when they expect interest rates to fall, the risk premium typically keeps the yield curve sloping upward. The yield curve can only slope downward when people expect interest rates to fall a lot.

<figure><img src="/images/money-and-banking/yield-curve/ch-yc-inverted.svg" alt="The dashed expectations line falls steeply from 4.5% at 1 year to 2.0% at 30 years. The yield curve slopes downward from 4.5% at 1 year to 3.5% at 30 years."></figure>

A downward sloping, or inverted, yield curve is the case people care about most. Here a 1-year bond yields 4.5% and a 30-year bond yields only 3.5%, even though the 30-year bond is riskier. Investors want long-term bonds anyway, to lock in today's high interest rates before they fall. If you expect 1-year bonds to yield 1.5% in five years, you want as many long-term bonds at 3.5% to 4.5% as you can get today. Why would people expect interest rates to fall that much? Because they expect a recession, and they expect the Fed to lower the federal funds rate to increase the money supply.

### Yield Curve as an Economic Indicator

An inverted yield curve warns that a recession may be coming. The graph shows the 10-year government bond's yield minus the 3-month government bond's yield since 1960, with recessions shaded gray. When the line is below 0%, the yield curve is inverted.<sup class="fn-ref" id="fnref-1"><a href="#fn-1" aria-label="Footnote 1">1</a></sup>

<div class="time-chart" data-src="/images/money-and-banking/yield-curve/spread.json" data-label="10-year minus 3-month (%)" data-suffix="%" data-period="month" data-shade="/images/money-and-banking/yield-curve/recessions.json" aria-label="The 10-year minus 3-month government bond yield, monthly since 1960, with recessions shaded">
<figure class="wide"><img src="/images/money-and-banking/yield-curve/ch-spread.svg" alt="Line graph of the 10-year minus 3-month government bond yield, monthly from 1960 to 2026, with recessions shaded gray. The line usually sits between 0% and 4%. It falls below zero shortly before the recessions of 1970, 1973, 1980, 1981, 1990, 2001, 2008 and 2020. It also falls below zero from late 2022 to late 2024, with no recession afterward."></figure>
</div>
<script src="/assets/js/time-chart.js"></script>

There are two explanations for why inversions come before recessions.

1. **The inversion is a symptom.** On this view, the inversion doesn't cause the recession. It is an early sign of one, the same way a fever is a sign of an illness. This is the more widely accepted view. Suppose people start to believe the economy will get worse. Maybe the Fed says it is worried about the economy a year from now. People expect the Fed to lower interest rates through expansionary monetary policy, and that changes both bond markets.

- Savers want to buy and hold long-term bonds before interest rates fall, so demand for long-term bonds increases and supply decreases. They don't want their short-term bonds to mature when interest rates are low, since they would have to reinvest at a low rate, so they sell short-term bonds to buy long-term ones. Demand for short-term bonds decreases and supply increases.
- Borrowers want to issue short-term bonds instead of locking in today's high interest rates, since they can borrow again in a year when interest rates are lower. This adds to the supply of short-term bonds and reduces the supply of long-term bonds.

Research shows that savers react more than borrowers. Together, the price of long-term bonds rises and the price of short-term bonds falls, so long-term bonds now yield less than short-term bonds. The yield curve inverts because people already expect a recession.

<figure class="wide"><img src="/images/money-and-banking/yield-curve/ch-short-long.svg" alt="Two bond markets when a recession is expected. In the short-term bond market, supply shifts right and demand shifts left, so the price falls from P star to P prime. In the long-term bond market, supply shifts left and demand shifts right, so the price rises from P star to P prime."></figure>

2. **The inversion is the cause.** This is generally considered less likely, but is gaining popularity. Most borrowing in the economy is done by governments and businesses, and businesses watch interest rates closely. Suppose the yield curve inverts for some other, random reason not related to a recession. Businesses that believe the yield curve predicts recessions now expect the Fed to lower interest rates and the economy to get worse. Instead of reflecting people's expectations, the yield curve creates them.

- Borrowers wait for lower interest rates, so fewer people build or buy houses, start businesses or go to college.
- Borrowers expect a worse economy, when profits are lower and loans are harder to pay back, so they borrow less.
- People worried about losing their jobs save more and spend less.

Less borrowing and spending is exactly what causes a recession. This would be causation, not just correlation. Optimism works like a public good: everyone else's expectations affect you, no matter what you believe about the economy's future.

How good is the yield curve's track record? It inverted before each of the last 8 recessions, between 5 and 16 months before each one began. It also inverted 3 times with no recession afterward. Economists joke that the yield curve has predicted 11 of the last 8 recessions. Taken literally, an inverted yield curve is a necessary but not sufficient for a recession: every recession came after one, but not every inversion came before a recession. Two recent cases show the limits.

- **2020.** The yield curve inverted in 2019, and a recession began in early 2020. That counts as a success, but the recession was caused by COVID, which no one saw coming in 2019. The inversion couldn't have predicted a pandemic, and the pandemic didn't need an inversion. The two lined up by chance.
- **2022 to 2024.** The yield curve stayed inverted from late 2022 to late 2024, the longest inversion on record. The Fed was raising interest rates quickly to fight inflation, which pushed short-term interest rates up. As of 2027, no recession has followed.

How much should an inversion worry us? Recessions happen about every 7 or 8 years, so at any moment there is a good chance one starts within the next few years. Even a randomly chosen date is often followed by a recession. Economists also track a huge number of things, and some of them are bound to line up with recessions by chance. The yield curve may be one of them. The more often it seems to predict a recession, the more people believe in it, and the more power it gets to cause one. So even if the link started as pure coincidence, it may not stay that way.

## Quantitative Easing

**Quantitative Easing** is when the Fed makes open market purchases of long-term assets, usually long-term government bonds. These are the same open market purchases from {% include money-and-banking/chapter page="monetary-policy" %}, aimed at long-term bonds. There are two theories of how they lower interest rates.

1. **Portfolio Theory** says that when the Fed buys government bonds, those bonds leave the market. The Fed isn't a regular buyer in the bond market, so this is a decrease in supply, not an increase in demand. It's as if those bonds no longer exist since the Fed doesnt respond to changes in price.

<figure><img src="/images/money-and-banking/yield-curve/ch-qe-portfolio.svg" alt="Bond market with quantitative easing. Supply shifts left to S prime. The price rises from P star to P prime and quantity falls from Q star to Q prime. A point on S prime at the old price P star marks Q dagger, to the left of Q prime."></figure>

- $$Q^* - Q^\dagger$$ is how many bonds the Fed bought, which is how far supply shifted.
- The new quantity is $$Q'$$, not $$Q^\dagger$$. The price of bonds rises, so interest rates fall.
- With lower interest rates, businesses and people borrow more. $$Q' - Q^\dagger$$ is this new private borrowing. This is crowding in, and it stimulates the economy.

2. **Signaling Theory** says that when the Fed buys long-term bonds, it signals that it will keep interest rates low. While the Fed doesn't need to make a profit, it prefers to remain unintrusive. Because of this, the Fed does not like to have to create money for the sole reason of covering its loses, additionally, the Fed wants to make a profit since it gives those profits back to the government. When the Fed holds lots of government bonds, they make a profit by having interest rates low, leading to high prices. When the Fed buys lots of long-term bonds, people take this as a signal that the Fed will continue to keep interest rates low so that they can make a profit.

<figure class="wide"><img src="/images/money-and-banking/yield-curve/ch-qe-signal.svg" alt="Two graphs. In the long-term bond market, supply shifts left to S prime, so the price rises from P star to P prime. In the yield curve graph, the yield curve pivots down at the long end from YC to YC prime, and the dashed expectations line pivots down from Expectations to Expectations prime."></figure>

Government bonds are mostly long-term, so quantitative easing raises the price of long-term bonds and lowers their interest rates, with no effect on short-term bonds resulting in the Yield Curve pivoting downwards. Nothing about quantitative easing changes the risk premium, so the lower yield curve must come from lower expectations.

## Footnotes

<ol class="footnotes-list">
<li id="fn-1">FRED, Federal Reserve Bank of St. Louis: <a href="https://fred.stlouisfed.org/series/T10Y3MM">10-year Treasury minus 3-month Treasury (T10Y3MM)</a> from 1982, and <a href="https://fred.stlouisfed.org/series/GS10">GS10</a> minus <a href="https://fred.stlouisfed.org/series/TB3MS">TB3MS</a> before 1982, with <a href="https://fred.stlouisfed.org/series/USREC">recessions (USREC)</a>, monthly through November 2026. <a href="#fnref-1" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
</ol>

## Key Terms

{% include money-and-banking/key-terms/yield-curve.md %}

## Practice Problems

{% include money-and-banking/problems/yield-curve.md %}
