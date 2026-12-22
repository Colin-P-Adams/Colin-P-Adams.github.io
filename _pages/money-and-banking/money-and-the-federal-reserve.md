---
title: "Money and the Federal Reserve"
permalink: /money-and-banking/money-and-the-federal-reserve/
redirect_from: /money-and-banking/federal-reserve-and-money-supply/
---

{% include money-and-banking/toc %}

Money and banks are linked and cannot be separated. Most of the money in the economy is created by banks, not printed by the government. The US uses fiat money, which only works as long as people trust it, and keeping that trust is the job of the Federal Reserve.

## Value of the Financial System

I believe money and a functioning financial system are together the most important invention in human history. Without them, starting a business, improving technology, buying a home and almost everything else would be much harder. Here is what it does for us.

1. **It reduces the government's responsibilities.** When the financial system works, saving turns into spending, Say's Law holds and the economy fixes itself, just as classical economics says.
2. **It makes borrowing possible.** Money is borrowed for the most important things people do:
   - Starting a business, which creates jobs and new products
   - Buying a home, the "American dream"
   - Buying a car, so people can get to work
   - Going to college, which builds the skills that make us all better off
3. **It moves money to where it is needed most.** You save money because you don't need it right now. Whoever is willing to pay the most interest to borrow it needs it the most. A functioning financial system does this automatically.
4. **It lets people build wealth.** Money that isn't saved or invested earns nothing, and inflation makes it lose value every year. The ability to safely store money and earn interest makes it possible to build wealth.
5. **It creates money.** Remember the goldsmiths from {% include money-and-banking/chapter page="money-and-markets" %}, who wrote more IOUs than they had gold. Banks still do this today.

## How Banks Create Money

When you think of money, you should think of banks. Fifty years ago, many people were paid in cash and kept it at home. Today, most paychecks are direct deposited and purchases are made with debit or credit cards, so almost all money sits in a bank. Money moves from bank to bank, and people rarely touch it.

Banks make money by lending out deposits and charging interest, so they want to lend out as much as possible. The **Required Reserve Rate** is the share of deposits a bank must keep on hand instead of lending out. It makes banks less likely to run out of money when depositors want it back. Any reserves above the required amount are **Excess Reserves**. The required reserve rate was 10% from 1992 to 2020. As of 2027, it is 0%.

Suppose a bank has $100,000 in deposits and the required reserve rate is 20%. The bank must keep $20,000 in reserves.

$$
\begin{aligned}
\text{Required Reserves} &= \text{Deposits} \times \text{Required Reserve Rate}\\
    &= \$100{,}000 \times 0.20\\
    &= \$20{,}000
\end{aligned}
$$

If the bank keeps $25,000 in reserves, it has $5,000 in excess reserves.

$$
\begin{aligned}
\text{Excess Reserves} &= \text{Reserves} - \text{Required Reserves}\\
    &= \$25{,}000 - \$20{,}000\\
    &= \$5{,}000
\end{aligned}
$$

The bank earns no interest on this $5,000, so banks generally try to keep as little in excess reserves as possible.

Now suppose there is $400,000 in currency in the whole economy and the required reserve rate is still 20%. Here is what happens as the money moves through banks.

1. All $400,000 is eventually deposited in banks. The banks keep 20% ($80,000) and lend out the other $320,000.
2. The borrowers spend the $320,000, and the stores that receive it deposit it in their banks. Those banks keep $64,000 and lend out $256,000.
3. That $256,000 is spent and deposited again. Those banks keep $51,200 and lend out $204,800.

| Round | Deposited | Kept in Reserves | Loaned Out |
|:---|:---|:---|:---|
| 1 | $400,000 | $80,000 | $320,000 |
| 2 | $320,000 | $64,000 | $256,000 |
| 3 | $256,000 | $51,200 | $204,800 |
{: .narrow}

After three rounds, $976,000 has been deposited, even though there is only $400,000 in currency. It's as if several people are using the same dollar at the same time. You think of the money in your account as yours, and the person who borrowed it and spent it thinks of it as theirs too.

This process is the **Money Multiplier Effect**. It keeps going until the deposits get too small to matter. The **Money Multiplier** tells us the most money that can be created from each dollar of currency.

$$
\text{Money Multiplier} = \frac{1}{\text{Required Reserve Rate}} = \frac{1}{0.20} = 5
$$

$$
\begin{aligned}
\text{Maximum Amount of Money} &= \text{Currency} \times \text{Money Multiplier}\\
    &= \$400{,}000 \times 5\\
    &= \$2{,}000{,}000
\end{aligned}
$$

Two groups create money in the US.

1. **The Federal Reserve** changes the money supply on purpose. Its decisions are made with that goal in mind. We cover this in {% include money-and-banking/chapter page="monetary-policy" %}.
2. **Banks** create most of the money, through the money multiplier. They don't do it on purpose. They are trying to make a profit while managing their risk, and any effect on the money supply is a side effect.

## What Is Money

Think about all the money you have. Very little of it is probably cash. The money in your checking and savings accounts has been loaned out. Stocks are ownership in a company, not money. Bonds are money that someone else owes you. In a sense, almost nothing you think of as your money is actually money.

So what counts? Cash, a car and a house can all be traded for things you want, but they differ in **Liquidity**, how quickly something can be turned into money and spent. A $20 bill is pure money. A house is valuable, but selling it to buy groceries takes months. For this reason we can think of assets as being more or less like money than others.

<figure class="wide"><img src="/images/money-and-banking/money-and-the-federal-reserve/ch-liquidity.svg" alt="Liquidity scale from pure money to not money: a 20 dollar bill, a savings account, stocks, a car, and a house, each less liquid than the one before."></figure>

Since many things we use to make purchases are not cash, the Federal Reserve measures the money supply in two specific ways.

1. **M1** includes only the most liquid assets, the ones that are definitely money: currency (cash and coins), checking accounts and savings accounts.<sup class="fn-ref" id="fnref-1"><a href="#fn-1" aria-label="Footnote 1">1</a></sup> As of 2027, M1 is about $20 trillion.<sup class="fn-ref" id="fnref-2"><a href="#fn-2" aria-label="Footnote 2">2</a></sup>
2. **M2** is broader. It includes everything in M1 plus assets that are mostly like money: certificates of deposit (CDs) and money market mutual funds. As of 2027, M2 is about $23.5 trillion.

<figure class="wide"><img src="/images/money-and-banking/money-and-the-federal-reserve/ch-money-supply.svg" alt="Line graph of M1 and M2 from 1959 to 2026, in trillions of dollars. Both grow slowly for decades. M2 rises from about 15 trillion dollars in early 2020 to about 21 trillion by 2022, then reaches about 23.5 trillion by 2026. M1 jumps from about 4 trillion to about 16 trillion in May 2020, then reaches about 20 trillion by 2022 and stays near there."></figure>

These definitions change. Savings accounts were only in M2 until 2020, when they were moved into M1. That is why M1 jumps in 2020.<sup class="fn-ref" id="fnref-3"><a href="#fn-3" aria-label="Footnote 3">3</a></sup> There is no single answer to what money is. Some important things are not counted as money at all, including stocks, bonds and cryptocurrency.

## Federal Reserve

Since banks keep only a small share of their deposits to maximize profits, they can never pay all of their depositors at once. A **Bank Run** happens when many depositors withdraw their money at once because they fear the bank will fail. 

Bank runs are a self-fulfilling prophecy. Once some people withdraw, everyone else rushes to withdraw so they aren't the last in line, and the bank fails because of the run itself. Bank runs are now very infrequent, mostly because of the Federal Reserve, but they were common in the 1800s.

Congress created the Federal Reserve, the US central bank, in 1913 to stop bank runs. The Fed is independent although it has some ties to the federal government. Most importantly, its decisions don't need approval from the President or Congress. Its power has grown since 1913, both from new powers Congress has given it and from new tools the Fed has developed on its own.

Why do we need the Fed at all if most markets work well on their own? No one has to tell a market to raise or lower its prices. But some markets fail, and one reason is public goods. A **Public Good** is a good that is both non-rivalrous and non-excludable.

- **Non-Rivalrous**: my use of the good doesn't use up what you could have used. A sunset and national defense are non-rivalrous. A hamburger is rivalrous.
- **Non-Excludable**: there is no way to keep anyone from using the good. A sunset is non-excludable. A streaming subscription is excludable.

It's very hard to make a profit selling public goods, because people can free-ride on what others pay for. The benefits of the Fed, which we will come to see are stable prices and steady employment, are public goods. We all enjoy them, and your enjoyment doesn't take away from mine. Without the Fed, no bank would be able to make a profit off providing such services and so they wouldn't exist.

The Fed is led by the **Board of Governors**, which has 7 members.

- Each governor is appointed by the President and confirmed by the Senate.
- Each serves a 14-year term, and a new term starts every 2 years. The long, staggered terms is designed to keep governors focused on the long run and separate from politics.
- One governor serves as the Chair of the Fed, one of the most closely watched jobs in the world. Kevin Warsh became Chair in May 2026, replacing Jerome Powell.

<figure><img src="/images/money-and-banking/money-and-the-federal-reserve/ch-board-terms.svg" alt="Timeline of seven overlapping 14-year terms on the Board of Governors. Governor 1 serves from 2026 to 2040, and each of the next six governors starts 2 years after the one before, ending with Governor 7 from 2038 to 2052."></figure>

The Fed is split into 12 districts, each with its own regional Federal Reserve Bank. Georgia is in the Atlanta district. The **Federal Open Market Committee (FOMC)** sets monetary policy which we will talk about in {% include money-and-banking/chapter page="monetary-policy" title=true %}. Its 12 members are the 7 governors, the president of the Federal Reserve Bank of New York, and 4 of the other 11 regional bank presidents, who take turns.

### Dual Mandate

Congress gave the Fed two goals, called the **Dual Mandate**.

1. **Maximize employment**
2. **Price stability**: low inflation and stable interest rates

The graph below shows the unemployment rate, the inflation rate and the 30-year mortgage rate since 1971. Notice how much they have moved around.<sup class="fn-ref" id="fnref-4"><a href="#fn-4" aria-label="Footnote 4">4</a></sup>

<figure class="wide"><img src="/images/money-and-banking/money-and-the-federal-reserve/ch-rates.svg" alt="Line graph of the 30-year mortgage rate, the unemployment rate and the inflation rate from 1971 to 2026. Mortgage rates peak above 18 percent in 1981, fall below 3 percent in late 2020, and rise to about 7 percent by 2026. Inflation peaks near 15 percent in 1980, falls below zero in 2009, and spikes to about 9 percent in 2022. Unemployment peaks near 11 percent in 1982, about 10 percent in 2009, and about 15 percent in April 2020."></figure>

Price stability is incredibly important in an economy. Some famous examples of economies with extreme inflation are Zimbabwe in 2010 where money became so worthless people began using bills as fuel for fire or Germany in the 1920s which destroyed their economy and trust in the government ultimately leading to the rise of Adolf Hitler. 

We have three categories of inflation.

1. **Hyperinflation**: the inflation rate itself keeps increasing. Prices aren't just rising, they are rising faster and faster, as in the table below. Once this process starts, there is no way to stop it. People spend their money as fast as they can before it loses value and may ask to be paid in another currency. Zimbabwe had hyperinflation around 2008, and its government printed a $100 trillion bill.

   | Year | Inflation Rate |
   |:---|:---|
   | 1 | 3% |
   | 2 | 6% |
   | 3 | 12% |
   | 4 | 25% |
   | 5 | 50% |
   {: .narrow}

2. **Deflation**: prices fall, so each dollar is worth more over time. If prices fall 10%, a dollar buys 10% more. This sounds good, but it causes problems.
   - People delay purchases, especially big ones, because things will be cheaper later. Less spending hurts the economy.
   - People hoard cash instead of saving it in the financial system.
   - Banks struggle to make a profit, because the money they hold is worth more when you withdraw it than when you deposited it. They may charge negative interest rates, so you deposit $5,000 and can only withdraw $4,750 a few years later. This discourages saving in banks and decreases the money supply since those dollars don't get the money multiplier effect .

   Deflation can turn into a deflation spiral. Spending falls, so demand falls and prices drop. People expect prices to keep falling, so they spend even less, and prices drop again. This is another example of a self-fulfilling prophecy of which we will see many.

   <figure><img src="/images/money-and-banking/money-and-the-federal-reserve/ch-deflation.svg" alt="Goods market during deflation. Demand shifts left from D to D prime, so the price falls from P star to P prime and the quantity falls from Q star to Q prime."></figure>

3. **Low inflation**: about 2% to 3% a year. This avoids hyperinflation and gives a buffer against deflation. Low inflation also encourages people to make purchases and lets banks make a profit. The Fed's official target is 2%.

How does the Fed actually pursue these goals? That is the subject of {% include money-and-banking/chapter page="monetary-policy" title=true %}.

## Footnotes

<ol class="footnotes-list">
<li id="fn-1">Officially, M1 also includes traveler's checks. They are now such a tiny share of M1 that the Fed stopped reporting them separately in 2019. <a href="#fnref-1" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-2">M1 and M2 numbers and the graph are from FRED (<a href="https://fred.stlouisfed.org/series/M1SL">M1</a> and <a href="https://fred.stlouisfed.org/series/M2SL">M2</a>), as of October 2026. <a href="#fnref-2" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-3">Savings accounts moved from M2 to M1 in May 2020. That change doesn't affect M2, since everything in M1 is also in M2. M2 grew quickly from 2020 to 2022 because of the government's response to COVID: stimulus checks, business loans and the Fed's bond purchases all added money to bank accounts, and people saved more of their income. <a href="#fnref-3" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
<li id="fn-4">Data are from FRED: <a href="https://fred.stlouisfed.org/series/UNRATE">unemployment rate</a>, <a href="https://fred.stlouisfed.org/series/CPIAUCSL">inflation rate</a> (percent change in CPI from a year earlier) and <a href="https://fred.stlouisfed.org/series/MORTGAGE30US">30-year mortgage rate</a>, through November 2026. <a href="#fnref-4" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
</ol>

## Key Terms

{% include money-and-banking/key-terms/money-and-the-federal-reserve.md %}

## Practice Problems

{% include money-and-banking/problems/money-and-the-federal-reserve.md %}
