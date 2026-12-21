---
title: "Time Value of Money"
permalink: /money-and-banking/time-value-of-money/
---

{% include money-and-banking/toc %}

A dollar today is worth more than a dollar in the future, because a dollar today can be saved and earn interest. This chapter shows how to move money through time: what money today will be worth in the future, what money in the future is worth today, and how inflation and risk change both answers. Every chapter on financial markets after this one builds on these tools.

## Future Value

Suppose you save $200 in a savings account that pays a 5% interest rate, written $$i$$. After one year, you have your $200 plus 5% of it in interest.

$$
\begin{aligned}
\text{Value in 1 Year} &= \$200 + 0.05 \times \$200\\
    &= \$200 + \$10\\
    &= \$210
\end{aligned}
$$

This simplifies to multiplying by $$(1 + i)$$.

$$
\begin{aligned}
\text{Value in 1 Year} &= \$200(1 + i)\\
    &= \$200(1.05)\\
    &= \$210
\end{aligned}
$$

Now leave the money in the account for a second year. The second year's interest is 5% of $210, not 5% of $200.

$$
\begin{aligned}
\text{Value in 2 Years} &= \text{Value in 1 Year}(1 + i)\\
    &= \$210(1.05)\\
    &= \$220.50
\end{aligned}
$$

You earn $10.50 in interest in the second year, more than the $10 you earned in the first year. The second year's interest is earned on both the original $200, called the **Principal**, and the $10 of interest from the first year. Earning interest on your interest is called **Compound Interest**.

We can also write the value in two years using only the value today.

$$
\begin{aligned}
\text{Value in 2 Years} &= [\$200(1.05)](1.05)\\
    &= \$200(1.05)^2\\
    &= \$220.50
\end{aligned}
$$

Each year multiplies by $$(1 + i)$$ once more, so the value in $$n$$ years is the value today multiplied by $$(1 + i)$$ a total of $$n$$ times. The value in $$n$$ years is the **Future Value**, and the value today is the **Present Value**.

$$
\text{Future Value} = \text{Present Value}(1 + i)^n
$$

## Present Value

The same formula works in reverse. Dividing both sides by $$(1 + i)^n$$ gives the present value of money received in the future.

$$
\text{Present Value} = \frac{\text{Future Value}}{(1 + i)^n}
$$

This answers questions like "How much do I need to save today to reach a goal?" or "What is a future payment worth today?"

Suppose you own a piece of land that you know for certain will be worth $200,000 in 10 years. If the risk-free interest rate is 3%, what is the land worth today?

$$
\begin{aligned}
\text{Present Value} &= \frac{\$200{,}000}{(1.03)^{10}}\\
    &= \frac{\$200{,}000}{1.34392}\\
    &= \$148{,}818.78
\end{aligned}
$$

Now suppose the risk-free interest rate is 5% instead.

$$
\begin{aligned}
\text{Present Value} &= \frac{\$200{,}000}{(1.05)^{10}}\\
    &= \frac{\$200{,}000}{1.62889}\\
    &= \$122{,}782.65
\end{aligned}
$$

The land pays the same $200,000 either way, but it is worth about $26,000 less today when the interest rate is higher. When interest rates increase, present value decreases. A higher interest rate means you could grow a smaller amount today into $200,000, so the future payment is worth less today.

## Fisher Equation

Interest rates alone don't tell you how much your money grows, because inflation makes each dollar buy less. The **Fisher Equation** connects interest rates and inflation.

$$
i = r + E[\pi]
$$

- $$i$$ is the **Nominal Interest Rate**, the interest rate you see on an account or loan.
- $$r$$ is the **Real Interest Rate**, the interest rate adjusted for inflation.
- $$E[\pi]$$ is the **Expected Inflation Rate**. If you don't invest your money, it loses this much value.

We usually rewrite the Fisher Equation to solve for the real interest rate.

$$
r = i - E[\pi]
$$

When looking ahead, we use expected inflation. When looking back at a past year, we use the inflation that actually happened, $$\pi$$.

Suppose you earn 4% in a savings account and expect no inflation, so money is worth the same next year as it is this year.

$$
\begin{aligned}
r &= i - E[\pi]\\
    &= 4\% - 0\%\\
    &= 4\%
\end{aligned}
$$

Now suppose you earned 0.5% in a savings account during a year when inflation was 3%. This is close to normal for savings accounts.

$$
\begin{aligned}
r &= i - \pi\\
    &= 0.5\% - 3\%\\
    &= -2.5\%
\end{aligned}
$$

Your account balance grew, but it buys 2.5% less than it did a year earlier. When inflation is high, the real interest rate can be very negative. Earning 2% in a year with 8% inflation gives a real interest rate of $$2\% - 8\% = -6\%$$.

### Inflation and Interest Rates

Interest rates and expected inflation move together. Suppose expected inflation rises from 1% to 4%.

- **Savers** expect their money to lose value faster, so saving is less attractive. They might as well spend their money now. The supply of loanable funds decreases.
- **Borrowers** want to borrow now, before money is worth less. The demand for loanable funds increases.

Together, these increase interest rates. The real interest rate stays the same, so the nominal interest rate rises by the same 3 percentage points as expected inflation.

| | Before | After |
|:---|:---|:---|
| $$E[\pi]$$ | 1% | 4% |
| $$i$$ | 3% | 6% |
| $$r$$ | 2% | 2% |
{: .narrow}

<figure><img src="/images/money-and-banking/time-value-of-money/ch-inflation-increase.svg" alt="Loanable funds market when expected inflation rises. Supply shifts left to S prime and demand shifts right to D prime. The interest rate rises from I star equals 3 percent to I prime equals 6 percent, and the quantity stays at Q star."></figure>

The quantity of loanable funds could go up, go down, or stay the same, depending on which shift is larger. This is the law of concurrent shifts: when supply and demand both shift, we can know what happens to the interest rate or to quantity, but not both.

The opposite happens when expected inflation falls. Suppose expected inflation drops from 4% back to 1%. Saving now looks more attractive, so the supply of loanable funds increases. Borrowers wait for lower interest rates, so the demand for loanable funds decreases. The interest rate falls from 6% to 3%.

<figure><img src="/images/money-and-banking/time-value-of-money/ch-inflation-decrease.svg" alt="Loanable funds market when expected inflation falls. Supply shifts right to S prime and demand shifts left to D prime. The interest rate falls from I star equals 6 percent to I prime equals 3 percent, and the quantity stays at Q star."></figure>

## Risk

Suppose I offer you a choice between two coin flips, played for real.

1. **Bet 1**: heads, you win $2,200,000; tails, you win $1,800,000.
2. **Bet 2**: heads, you win $3,000,000; tails, you win $1,000,000.

Both bets have the same expected outcome, $2,000,000, but bet 2 is much riskier. Most people choose bet 1. The extra risk in bet 2 earns you nothing, since its expected outcome is no higher.

Risk that comes with no extra return is called **Idiosyncratic Risk**. A third bet that pays $2,000,000 on heads or tails has none of it: you get the same expected outcome with no risk at all.

Some risk can't be avoided. **Systematic Risk** is the risk necessary to earn a given level of return. To earn more return, you must take on more systematic risk. This doesn't mean more risk always earns more reward. Taking on idiosyncratic risk, like choosing bet 2, adds risk without adding any return.

Next, we use present value to price one of the most important assets in financial markets, in {% include money-and-banking/chapter page="bonds" title=true %}.

## Key Terms

{% include money-and-banking/key-terms/time-value-of-money.md %}

## Practice Problems

{% include money-and-banking/problems/time-value-of-money.md %}
