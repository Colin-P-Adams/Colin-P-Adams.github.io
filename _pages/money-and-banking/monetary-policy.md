---
title: "Monetary Policy"
permalink: /money-and-banking/monetary-policy/
---

{% include money-and-banking/toc %}

The Federal Reserve can't hire workers or set prices, but it can change how much money there is. This chapter covers how the Fed uses the money supply to steady the economy, the five tools it uses to change the money supply, and how this compares to fiscal policy.

## Goal of Monetary Policy

**Monetary Policy**, adjusting the money supply to speed up or slow down the economy, has the same goal as counter-cyclical fiscal policy from {% include money-and-banking/chapter page="keynesian-economics" %}: make the bad times better and the good times a little less good. People are risk averse, so they are happier when the economy grows steadily than when it swings between booms and busts. Like fiscal policy, monetary policy doesn't wait for the economy to fix itself. It takes the Keynesian view that the Fed should step in.

**In a recessionary gap**, the Fed increases the money supply.

- People have more money, on average, so they spend more on things like cars and houses, and more businesses start or stay open.
- Interest rates fall, so borrowing is cheaper. People borrow more to spend and to start businesses.

Both increase aggregate demand, which moves the economy toward full employment.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-recessionary-gap-fix.svg" alt="Increasing the money supply in a recessionary gap. AD shifts right to AD prime, and output rises from Y star to Y prime, which equals Y N. CPI does not change."></figure>

**At full employment**, the Fed decreases the money supply.

- People have less money, on average, so they spend less and fewer businesses open.
- Interest rates rise, so borrowing is more expensive. People borrow less.

Both decrease aggregate demand, which brings prices back down while the economy stays at full employment.

<figure><img src="/images/money-and-banking/keynesian-economics/ch-contractionary-policy.svg" alt="Decreasing the money supply at full employment. AD shifts left to AD prime along the vertical part of AS. CPI falls from CPI star to CPI prime while output stays at Y N."></figure>

The graph below shows the unemployment rate, the inflation rate and the 30-year mortgage rate since 1971.<sup class="fn-ref" id="fnref-1"><a href="#fn-1" aria-label="Footnote 1">1</a></sup> Notice how they move together. When inflation was near 15% around 1980, the Fed sharply decreased the money supply. Mortgage rates rose above 18%, unemployment rose to nearly 11%, and inflation fell. In 2020, unemployment jumped to nearly 15%, so the Fed increased the money supply, and mortgage rates fell below 3%. When inflation rose to about 9% in 2022, the Fed reversed course, and mortgage rates rose again.

<figure class="wide"><img src="/images/money-and-banking/money-and-the-federal-reserve/ch-rates.svg" alt="Line graph of the 30-year mortgage rate, the unemployment rate and the inflation rate from 1971 to 2026. Mortgage rates peak above 18 percent in 1981, fall below 3 percent in late 2020, and rise to about 7 percent by 2026. Inflation peaks near 15 percent in 1980, falls below zero in 2009, and spikes to about 9 percent in 2022. Unemployment peaks near 11 percent in 1982, about 10 percent in 2009, and about 15 percent in April 2020."></figure>

## Changing the Money Supply

The Fed decides how much money there should be, which is the hard part. It doesn't print money. The US Treasury, part of the federal government, prints it when the Fed tells it to, which is the easy part. The real problem is getting new money into the economy, or taking money out. The Fed has five tools for this.

### Open Market Operations

**Open Market Operations** are the Fed buying or selling things in the economy, usually government bonds that already exist.

- **Open market purchases** increase the money supply. The Fed pays with new money that didn't exist before. During COVID, the Fed bought nearly $5 trillion this way.
- **Open market sales** decrease the money supply. The Fed sells bonds it already owns and deletes the money it receives.

Both are very fast. Their downside is that they are intrusive: the Fed doesn't want to own large amounts of anything. Open market sales have a second limit: the Fed can only sell what it has already bought.

### Required Reserve Rate

The required reserve rate from {% include money-and-banking/chapter page="money-and-the-federal-reserve" %} sets the money multiplier, and so the most money there can be.

**Lowering the required reserve rate** quickly increases the money supply. Suppose the Fed lowers it to 4%, and there is $200,000 in currency.

$$
\text{Money Multiplier} = \frac{1}{0.04} = 25
$$

$$
\begin{aligned}
\text{Maximum Amount of Money} &= \text{Currency} \times \text{Money Multiplier}\\
    &= \$200{,}000 \times 25\\
    &= \$5{,}000{,}000
\end{aligned}
$$

**Raising the required reserve rate** does not easily decrease the money supply. Suppose a bank has $200 billion in deposits and $21 billion in reserves, and the Fed raises the required reserve rate from 10% to 12%. The bank now needs $24 billion in reserves, so it must borrow $3 billion. Normally it would borrow from other banks, but most banks are now short of reserves too, so there isn't enough to go around. Banks have to borrow from the Fed, and that loan is new money, which increases the money supply. To actually decrease the money supply, the Fed has to announce a higher required reserve rate years in advance, so banks have time to build up their reserves.

### Discount Rate

Banks can borrow reserves from two places, and each has its own interest rate.

- The **Discount Rate (DR)** is the interest rate banks pay when they borrow from the Fed.
- The **Federal Funds Rate (FFR)** is the interest rate banks pay when they borrow from other banks.

Suppose a bank has $300 million in deposits and $28 million in reserves, and the required reserve rate is 10%. It needs $2 million more in reserves. The discount rate is 6% and the federal funds rate is 4%. Like anyone, the bank borrows wherever the rate is lowest, so it borrows from other banks at 4%. Now suppose the Fed lowers the discount rate to 3%. Banks now borrow from the Fed, and that loan is new money.

The discount rate works as a **Price Ceiling** on the federal funds rate, a maximum price. Banks can borrow as much as they want from the Fed, so they will never pay another bank more than the discount rate. If the discount rate is above the federal funds rate, the ceiling doesn't bind, and lowering it does nothing, as long as it stays above the federal funds rate. A legal limit of $100 on a movie ticket that costs $15 doesn't change anything. This means:

- Lowering the discount rate increases the money supply only if it goes below the federal funds rate.
- Raising the discount rate never decreases the money supply. Raising a ceiling that already doesn't bind does nothing.

### Interest on Reserves

**Interest on Reserves (IOR)** is the interest rate the Fed pays banks on reserves they keep at the Fed. In {% include money-and-banking/chapter page="money-and-the-federal-reserve" %}, excess reserves earned no interest. Reserves kept at the Fed do earn interest, just less than banks could earn by lending them out.

Raising the interest on reserves affects the money supply in two ways.

1. The interest is paid with new money, which increases the money supply.
2. Banks keep more money at the Fed instead of lending it out, which decreases the money supply.

The interest on reserves also works as a **Price Floor** on the federal funds rate, a minimum price. Banks can keep money at the Fed with no risk and get it back at any time, so they will never lend to another bank for less than the interest on reserves. Raising the interest on reserves above the federal funds rate pushes the federal funds rate up and decreases the money supply. This second effect is much bigger than the first.

### Federal Funds Rate Targeting

The federal funds rate is the Fed's most important tool and the least intrusive. To see why, suppose a bank has $5 million in excess reserves. It has three options.

1. Keep it at the Fed and earn the interest on reserves. This creates no new money.
2. Lend it to another bank at the federal funds rate.
3. Lend it to customers.

Options 2 and 3 both increase the money supply through the money multiplier. A low federal funds rate makes it cheap for banks to borrow reserves if they run short, so they lend more aggressively and keep fewer excess reserves. This brings the economy closer to the maximum money supply. A high federal funds rate makes banks skittish, so they lend less.

Banks set the federal funds rate through supply and demand. The Fed can't set it directly, but **Federal Funds Rate Targeting** lets the Fed choose it anyway. Because the discount rate is a ceiling and the interest on reserves is a floor, the Fed sets the discount rate just above its target and the interest on reserves just below it, which traps the federal funds rate in between. {% include money-and-banking/chapter page="federal-funds-market" title=true %} shows how this works.

Each of the first four tools also changes the federal funds rate, and that effect is much bigger than the tool's direct effect. When the federal funds rate falls, banks get more aggressive with loans, and the money supply increases a lot. When it rises, banks get skittish, and the money supply decreases a lot.

### Summary

| Tool | Increase the Money Supply | Decrease the Money Supply |
|:---|:---|:---|
| Open market operations | Buy bonds | Sell bonds, but only what the Fed owns |
| Required reserve rate | Lower it | Raise it, announced years in advance |
| Discount rate | Lower it below the FFR | Doesn't work |
| Interest on reserves | Not used | Raise it above the FFR |
| Federal funds rate | Target a lower rate | Target a higher rate |

## Monetary vs Fiscal Policy

How does monetary policy hold up against the five criticisms of fiscal policy from {% include money-and-banking/chapter page="keynesian-economics" %}?

1. **Overcooked economy**: still a problem. Increasing the money supply at full employment only creates inflation.
2. **Perverse incentives**: still a problem. Banks take more risks when interest rates are low.
3. **Crowding out**: monetary policy does the opposite. Increasing the money supply increases the supply of loanable funds and lowers interest rates, so it is easier for everyone else to borrow. This is sometimes called "crowding in."

   <figure><img src="/images/money-and-banking/money-and-markets/loanable-funds-supply-increase.svg" alt="Loanable funds market when the money supply increases. Supply shifts right to S prime, so the interest rate falls from I star to I prime and the quantity of loanable funds rises from Q star to Q prime."></figure>

4. **Time lags**: mostly solved. The recognition lag is still there, since the Fed sees the same data as everyone else. But there is no legislative lag, because the Fed doesn't pass laws, and no implementation lag, because it can act immediately.
5. **Debt**: monetary policy decreases government debt instead of increasing it. Creating money earns seigniorage, and the Fed normally gives its profits back to the federal government each year.

Monetary policy fixes the economy faster than waiting for it to fix itself, as classical economics would, and it avoids most of the problems with fiscal policy. Since the federal funds rate is at the center of it all, {% include money-and-banking/chapter page="federal-funds-market" title=true %} looks at the market where that rate is set.

## Footnotes

<ol class="footnotes-list">
<li id="fn-1">Data are from FRED: <a href="https://fred.stlouisfed.org/series/UNRATE">unemployment rate</a>, <a href="https://fred.stlouisfed.org/series/CPIAUCSL">inflation rate</a> (percent change in CPI from a year earlier) and <a href="https://fred.stlouisfed.org/series/MORTGAGE30US">30-year mortgage rate</a>, through November 2026. <a href="#fnref-1" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
</ol>

## Key Terms

{% include money-and-banking/key-terms/monetary-policy.md %}

## Practice Problems

{% include money-and-banking/problems/monetary-policy.md %}
