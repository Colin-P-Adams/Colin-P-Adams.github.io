---
title: "Keynesian Economics"
permalink: /money-and-banking/keynesian-economics/
---

{% include money-and-banking/toc %}

The second mainstream view of macroeconomics is **Keynesian Economics**, which says the government can fix the economy when it doesn't fix itself. John Maynard Keynes developed it in the 1930s, when the Great Depression had dragged on for years and the economy still wasn't fixing itself the way classical economists predicted.

## Model Setup

Classical economists say the economy will fix itself in the long run. Keynes had an iconic response: "In the long run we are all dead." Keynes believed that we should prioritize helping people who are suffering now. For this reason, the Keynesian model has no long run. It has only two curves: aggregate supply and aggregate demand.

### Aggregate Supply

There is a single **Aggregate Supply (AS)** curve instead of separate short-run and long-run curves.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-aggregate-supply.svg" alt="Keynesian aggregate supply curve. AS is horizontal until output reaches Y N, then turns vertical."></figure>

The AS curve has two parts.

1. **The horizontal part** is where $$RGDP < NRGDP$$. The economy is underproducing, so the unemployment rate is above 4.5%. There are idle resources, like unemployed workers and empty factories, so firms can hire those workers and produce more without raising prices.
2. **The vertical part** is **Full Employment**, where $$RGDP = NRGDP$$ and the unemployment rate is at or below 4.5%. Output can't increase any further.

Why can't RGDP go above NRGDP? At full employment, nearly everyone who wants a job has one, and the factories are already running. The only way for one firm to produce more is to hire workers away from another firm, which then produces less. Total output doesn't change.

So what happens if people want to buy more anyway? Suppose builders can build at most 1,000 houses a year, but people want to buy 1,200. This is a shortage, just like the one in {% include money-and-banking/chapter page="money-and-markets" %}. Normally, a higher price would lead builders to build more. Here they can't, so the price rises until only 1,000 people still want to buy. Firms also have to offer higher wages to win workers from each other, which raises their costs and pushes prices up even more. The economy produces the same amount as before, but everything costs more. This is why AS is vertical at NRGDP.

One of the biggest differences between Keynesian and classical economics is that Keynes never believes the economy is doing too well. Output can never be higher than NRGDP ($$Y^N$$), so there is no inflationary gap to consider. Classical economists think the economy can produce more than NRGDP for a while, but can't sustain it. Keynes treats NRGDP as a hard limit.

### Aggregate Demand

Aggregate demand (AD) is the same as it was in {% include money-and-banking/chapter page="classical-economics" %}. It slopes downward, since people buy fewer goods and services when CPI increases. Where AD crosses AS tells us how the economy is doing. There are only two scenarios: AD crosses the horizontal part of AS in a recessionary gap, and it crosses the vertical part at full employment.

## Recessionary Gaps

In a recessionary gap, output is below full employment ($$Y^* < Y^N$$).

<figure><img src="/images/money-and-banking/keynesian-economics/ch-recessionary-gap.svg" alt="Keynesian recessionary gap. AD crosses the horizontal part of AS at CPI star and Y star, to the left of Y N."></figure>

The economy has idle workers and factories, but not enough people are buying. Classical economists would do nothing and wait for wages to fall. Keynes would say that people are suffering now and the economy may not fix itself, so the government should use **Expansionary Fiscal Policy**, which increases aggregate demand in two ways.

1. **Cut taxes.** People keep more of their income, so they have more to spend.
2. **Raise government spending.** When the government builds a road, it buys materials and pays workers, who then spend that money elsewhere.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-recessionary-gap-fix.svg" alt="Fixing a recessionary gap with expansionary fiscal policy. AD shifts right to AD prime, and output rises from Y star to Y prime, which equals Y N. CPI does not change."></figure>

AD shifts right until the economy reaches full employment ($$Y' = Y^N$$). Output increases, and prices stay the same.

Compare this to the classical fix, where SRAS shifts right on its own because wages fall. Keynesian economics shifts demand instead of supply, and the government causes the shift.

### Keynesian Multiplier

How much does the government need to spend to close a recessionary gap? Less than the size of the gap, because each dollar gets spent more than once.

Suppose you find $1 on the sidewalk and keep it. You can spend all of it, part of it, or none of it, and you save whatever is left. The share you spend is the **Marginal Propensity to Consume (MPC)**. "Marginal" means we only look at the next dollar, not at everything a person earns. If you get a $1,000 bonus, spend $750 of it, and save $250, your MPC is $750 / $1,000 = 0.75.

Suppose everyone's MPC is 0.75 and the government spends $1 to build a road. The construction worker earns the $1 and spends $0.75 at a grocery store. The grocer earns that $0.75 and spends $0.56 of it (75% of $0.75), and so on. Adding up every round, the government's $1 creates $4 of total spending.

This is the **Keynesian Multiplier**, the total spending created by each dollar of government spending. It depends on the MPC.

$$
\begin{aligned}
\text{Keynesian Multiplier} &= \frac{1}{1 - MPC} \\[6pt]
&= \frac{1}{1 - 0.75} = 4
\end{aligned}
$$

The higher the MPC, the more of each dollar gets passed on, so the larger the multiplier.

Now suppose RGDP is $29.4 trillion and NRGDP is $30 trillion, so the recessionary gap is $600 billion. Since each dollar the government spends increases RGDP by $4, we divide the gap by the multiplier.

$$
\begin{aligned}
\text{Spending Needed} &= \frac{\text{Recessionary Gap}}{\text{Keynesian Multiplier}} \\[6pt]
&= \frac{\$600 \text{ billion}}{4} \\[6pt]
&= \$150 \text{ billion}
\end{aligned}
$$

## Full Employment

At full employment, the economy is producing as much as it can ($$Y^* = Y^N$$).

<figure><img src="/images/money-and-banking/keynesian-economics/ch-full-employment.svg" alt="Full employment. AD crosses the vertical part of AS, so output Y star equals Y N and the price level is CPI star, above the horizontal part of AS."></figure>

Unlike classical economists, Keynes doesn't worry that the economy is "too hot" or that people will make poor decisions, so he doesn't think full employment needs to be fixed. He doesn't think the government should do nothing either. This is the time for **Contractionary Fiscal Policy**, which decreases aggregate demand by raising taxes and cutting government spending.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-contractionary-policy.svg" alt="Contractionary fiscal policy at full employment. AD shifts left to AD prime along the vertical part of AS. CPI falls from CPI star to CPI prime while output stays at Y N."></figure>

Prices come back down, and the economy stays at full employment. The government also ends up with extra money, which it can use to pay for expansionary fiscal policy during the next recessionary gap.

Together, these two policies make up **Counter-Cyclical Fiscal Policy**, where the government pushes against whatever the economy is doing. It spends more in bad times to help people now, and it saves in good times to pay for it.

Why would anyone want the government to make the good times less good? Because people are **Risk Averse**: they prefer a sure thing over a gamble. Suppose I offer you a choice between two coin flips, played for real.

1. **Bet 1**: heads, you win $600,000; tails, you win $400,000.
2. **Bet 2**: heads, you win $900,000; tails, you win $100,000.

Both bets have the same expected outcome, $500,000, but most people choose bet 1. Imagine choosing bet 2 and getting tails. You still won $100,000, but you would probably be upset, since bet 1 would have paid you $300,000 more on the same flip. The best bet of all pays $500,000 on heads or tails. People don't always avoid risk (think of sports betting), but when it comes to large amounts of money and their real lives, they are very risk averse.

The economy works the same way. As we saw in {% include money-and-banking/chapter page="classical-economics" %}, RGDP has grown about 3% a year on average, but not in a straight line. People are happier when the economy grows steadily every year than when it swings between booms and busts with the same average. Counter-cyclical fiscal policy tries to make the economy more like the sure bet: it makes the bad times better and the good times a little less good, smoothing out growth.

## Criticisms

The expansionary fiscal policy Keynes promoted has five main problems.

### Overcooked Economy

The government doesn't know exactly how much to increase AD. If it does too much, or if the economy is already at full employment, AD shifts along the vertical part of AS. Output can't increase, so the only result is higher prices. This is an overcooked economy: inflation with no benefit.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-overcooked-economy.svg" alt="An overcooked economy. AD shifts right to AD prime along the vertical part of AS. Output stays at Y N while CPI rises from CPI star to CPI prime."></figure>

### Perverse Incentives

If banks know the government will bail them out when they fail, they will take more risk. If a risky loan works out, the bank keeps the profit. If it doesn't, taxpayers cover the loss. This is an example of **Moral Hazard**, where someone acts differently because other people will pay for the consequences. Bailing out banks during the Great Recession may have helped the economy at the time, but it also taught banks that they could be rescued again.

### Crowding Out

**Crowding Out** is when government spending or borrowing hurts private businesses. It can happen in two ways.

1. **Direct Crowding Out** is when the government does something a private business would have done. If the government builds a library, no one will open a private one. The government's spending replaces private spending instead of adding to it.
2. **Indirect Crowding Out** happens through the loanable funds market. The government almost always borrows to pay for expansionary fiscal policy since it has already budgeted to spend every dollar it collects in taxes. Every dollar it borrows is a dollar that businesses and households can't, so the supply of funds left for them decreases.

The graph below shows the loanable funds market for private borrowers only, meaning everyone except the government.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-indirect-crowding-out.svg" alt="Indirect crowding out in the loanable funds market for private borrowers only. The supply of funds available to private borrowers shifts left from S to S prime. The interest rate rises from I star to I prime and the quantity falls from Q star to Q prime. Q dagger, to the left of Q prime, is where S prime meets the original interest rate I star."></figure>

The going interest rate rises, and private borrowing falls from $$Q^*$$ to $$Q'$$. At the original interest rate, the government's borrowing would take $$Q^* - Q^\dagger$$ away from private borrowers. But the higher interest rate leads people to save more ($$Q' - Q^\dagger$$), so private borrowing only falls by $$Q^* - Q'$$, which is less than the amount the government borrows.

This means total borrowing increases, even though $$Q'$$ is less than $$Q^*$$. The graph leaves out the government's borrowing. Once we add it back in, total borrowing is higher than before by $$Q' - Q^\dagger$$, the extra saving.

Some people don't buy a house or start a business because the loan is now too expensive. This cancels out part of the increase in AD the government was trying to create, which makes the multiplier smaller than previously shown.

### Time Lags

Fiscal policy is slow. There are three lags between the start of a recession and when the policy helps.

1. **Recognition Lag**: it takes about 6 months to realize a recession is happening, since economic data comes out after the fact.
2. **Legislative Lag**: it takes about 6 months for Congress to write, negotiate, and pass a bill.
3. **Implementation Lag**: once the bill is signed, it takes time to hand out the money and start the programs.

The Great Recession is a good example. It began in December 2007, but the American Recovery and Reinvestment Act wasn't signed until February 2009, 14 months later. The recession ended in June 2009, and most of the money still hadn't gone out by the start of 2010.<sup class="fn-ref" id="fnref-1"><a href="#fn-1" aria-label="Footnote 1">1</a></sup> Unemployment was still high, so the money may have helped. But if the lags are long enough, the policy arrives after the economy has fixed itself, and the result is an overcooked economy.

### Debt

Counter-cyclical fiscal policy only works if the government saves during good times. There are three possibilities for its budget.

- **Budget Deficit**: the government spends more than it collects in taxes, and it borrows the difference.
- **Budget Surplus**: the government spends less than it collects in taxes. This is what pays for expansionary fiscal policy.
- **Balanced Budget**: the government spends exactly what it collects in taxes.

In practice, the US almost always runs a deficit, in good times and bad. As of 2027, the last surplus was in 2001.

| Federal Budget | 2026 Amount |
|:---|:---|
| Total spending | $7.4 trillion |
| Total revenue | $5.4 trillion |
| Deficit | $2.0 trillion |
| Social Security | $1.7 trillion |
| Medicare and Medicaid | $1.8 trillion |
| Net interest on debt | $1.1 trillion |
| Military | $0.9 trillion |
| Other spending | $1.9 trillion |
{: .narrow}

In 2026, the government spent more on interest for its existing debt than on the military.<sup class="fn-ref" id="fnref-2"><a href="#fn-2" aria-label="Footnote 2">2</a></sup>

<figure class="wide"><img src="/images/money-and-banking/keynesian-economics/ch-deficits.svg" alt="Line graph of the federal budget deficit each fiscal year from 2000 to 2026. The government ran surpluses in 2000 and 2001, shown below zero. Deficits then grew to about $0.4 trillion by 2004, jumped to $1.4 trillion in 2009, fell to about $0.4 trillion by 2015, peaked at $3.1 trillion in 2020, and were about $2.0 trillion in 2026."></figure>

Why not require a balanced budget every year? Because it makes recessionary gaps even worse. Suppose AD decreases and the economy enters a recessionary gap.

1. People earn and spend less, so the government collects less in taxes.
2. To keep the budget balanced, the government has to cut spending.
3. Less government spending decreases AD again, so tax revenue falls again, and the cycle repeats.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-balanced-budget.svg" alt="A balanced budget during a recessionary gap. AD shifts left to AD prime along the horizontal part of AS, so output falls from Y star to Y prime, even further below Y N."></figure>

The same thing happens in reverse at full employment. If AD increases, tax revenue increases, so the government spends more, which increases AD again and creates an overcooked economy. Output can't increase, so a balanced budget only creates inflation. A balanced budget is the opposite of counter-cyclical fiscal policy: it pushes the economy further in whatever direction it is already going.

## Classical vs Keynesian Economics

So who is right? Well, neither is correct all the time. Every recession is different, and if we knew exactly what to do, then I wouldn't include both in this book!

The biggest factor is whether Say's Law holds.

- **If financial markets work well**, the money people save is loaned out and spent. Production equals consumption, the economy fixes itself, and classical economics is valid. The government doesn't need to step in.
- **If financial markets work poorly**, some of the money people save is never spent. The economy doesn't fix itself, and Keynesian economics is valid. The government needs to step in.

Everything in macroeconomics hinges on financial markets, and financial markets depend on trust. This gives the government a second role: protecting that trust. If people don't trust the government or the banks, they won't save in the financial markets, and those markets will work poorly. A government that damages that trust will have to step in more often, which gives it more chances to make mistakes and damage trust again.

We will come back to both views throughout this book. Next, we turn to the institution created to keep people's trust in banks, in {% include money-and-banking/chapter page="money-and-the-federal-reserve" title=true %}.

## Footnotes

<ol class="footnotes-list">
<li id="fn-1">By the end of January 2010, about $298 billion of the $787 billion package had been spent or given out as tax relief, according to the <a href="https://obamawhitehouse.archives.gov/node/8933">White House</a>. <a href="#fnref-1" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-2">Years in the table and the graph are fiscal years, which end on September 30. The 2026 budget numbers are from the <a href="https://www.cbo.gov/system/files/2026-11/61986-MBR.pdf">Congressional Budget Office</a>, and the yearly deficits are from <a href="https://fred.stlouisfed.org/series/FYFSD">FRED</a>. <a href="#fnref-2" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
</ol>

## Key Terms

{% include money-and-banking/key-terms/keynesian-economics.md %}

## Practice Problems

{% include money-and-banking/problems/keynesian-economics.md %}
