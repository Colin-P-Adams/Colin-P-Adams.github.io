---
title: "Bonds"
permalink: /money-and-banking/bonds/
---

{% include money-and-banking/toc %}

Bonds are one of the main ways governments and businesses borrow money, and they are where the present value tools from {% include money-and-banking/chapter page="time-value-of-money" %} pay off. This chapter covers what a bond is, how to price one, the four types of bonds, and the market where bonds are bought and sold.

## Characteristics

A **Bond** is a promise of future payments. It works like an IOU: the borrower receives money today and promises to pay it back, with interest, later. Bonds are generally seen as fairly safe. They trade in two markets. New bonds are issued in the **Primary Market**, where the borrower receives money today in exchange for the promise of future payments. Existing bonds are sold by whoever holds them in the **Secondary Market**, where the buyer receives all of the bond's remaining payments. This is the market we focus on.

What is a bond worth? Its fair price is the present value of all of its payments. Suppose a bond pays $500 a year for the next two years and the interest rate is 4%.

$$
\begin{aligned}
\text{Fair Price} &= \frac{\$500}{1.04} + \frac{\$500}{1.04^2}\\
    &= \$480.77 + \$462.28\\
    &= \$943.05
\end{aligned}
$$

If this bond sells for less than $943.05, it's a good deal, and people will buy it. If it sells for much more, no one will buy it. Trading pushes its price toward $943.05.

A few terms describe every bond.

- **Face Value**, also called par value, is the amount borrowed when the bond is issued. Most bonds have a $1,000 face value.
- The **Coupon Rate** is the yearly interest paid on the face value. A bond with a $1,000 face value and a 6% coupon rate pays a $60 coupon payment every year until maturity.

  $$
  \text{Coupon Payment} = \text{Coupon Rate} \times \text{Face Value}
  $$

- **Maturity** is the date when the face value is repaid and the bond ends. It can be a few weeks away or 30 years away. At maturity, the borrower pays the last coupon and the face value, so the bond above pays $1,060 in its final year.
- The **Bond Price** is what the bond is actually worth today: the present value of its coupons and face value.
- The **Discount Rate** is the return an investor could earn on another investment with similar risk, also called the prevailing interest rate. This is a different discount rate from the one the Fed charges banks in {% include money-and-banking/chapter page="monetary-policy" %}.

Comparing the coupon rate to the discount rate tells you how the bond's price compares to its face value.

1. When the coupon rate equals the discount rate, the price equals the face value. The bond pays the prevailing interest rate, which is why a new bond sells for its face value.
2. When the coupon rate is greater than the discount rate, the price is greater than the face value. The bond pays more than you could get elsewhere.
3. When the coupon rate is less than the discount rate, the price is less than the face value. You could buy a new bond with a higher coupon rate for its face value instead.

This means that when the discount rate increases, the price of every existing bond decreases. Interest rates and bond prices move in opposite directions.

Suppose a bond has a $1,000 face value, 3 years to maturity, a 6% coupon rate, and a 4% discount rate. It pays a $60 coupon each year, plus the $1,000 face value at maturity.

$$
\begin{aligned}
\text{Bond Price} &= \frac{\$60}{1.04} + \frac{\$60}{1.04^2} + \frac{\$1{,}060}{1.04^3}\\
    &= \$57.69 + \$55.47 + \$942.34\\
    &= \$1{,}055.50
\end{aligned}
$$

The price is above the $1,000 face value, since the coupon rate is greater than the discount rate.

Now suppose a bond has a $1,000 face value, 12 years to maturity, a 0% coupon rate, and a 6% discount rate. Should you buy it for $480?

$$
\text{Bond Price} = \frac{\$1{,}000}{1.06^{12}} = \$496.97
$$

Yes. The bond is worth $496.97, more than its $480 price.

## Types

There are four types of bonds.

### Zero Coupon Bond

A **Zero Coupon Bond** makes one payment at maturity and no coupon payments along the way. It is the simplest type of bond. US government savings bonds and loans to friends and family work this way.

Suppose you will pay a lender $1,000 in 8 years and the discount rate is 4%. How much can you sell this bond for today?

$$
\text{Bond Price} = \frac{\$1{,}000}{1.04^8} = \$730.69
$$

To get $730.69 today, you have to pay back $1,000 in 8 years. Now suppose someone buys this bond for $730.69, and 2 years later the interest rate is 7%.

$$
\text{Bond Price} = \frac{\$1{,}000}{1.07^6} = \$666.34
$$

The price fell, even though the bond is 2 years closer to maturity, because the interest rate rose. The price the buyer originally paid doesn't matter. If the interest rate had stayed at 4% instead, the price would have risen.

$$
\text{Bond Price} = \frac{\$1{,}000}{1.04^6} = \$790.31
$$

As long as the interest rate doesn't change, a bond's price rises as it gets closer to maturity, since you are closer to getting your money back.

### Coupon Bond

A **Coupon Bond** pays coupons every year based on the coupon rate when it was issued, then repays the face value at maturity. Corporate bonds and some government bonds work this way. When a coupon bond is issued, the coupon rate is the discount rate, so its price equals its face value.

Suppose you borrow $5,000 today at a 5% coupon rate for 3 years. You pay $250 at the end of each of the first two years and $5,250 at the end of the third.

$$
\text{Bond Price} = \frac{\$250}{1.05} + \frac{\$250}{1.05^2} + \frac{\$5{,}250}{1.05^3} = \$5{,}000
$$

If the price were anything other than $5,000, one side would be getting a bad deal. Now the bond moves to the secondary market. What is it worth 6 months later, if the discount rate stays at 5%? Every payment is now 6 months closer.

$$
\begin{aligned}
\text{Bond Price} &= \frac{\$250}{1.05^{0.5}} + \frac{\$250}{1.05^{1.5}} + \frac{\$5{,}250}{1.05^{2.5}}\\
    &= \$243.98 + \$232.36 + \$4{,}647.14\\
    &= \$5{,}123.48
\end{aligned}
$$

The price of a coupon bond rises until each coupon is paid, then drops back down once the coupon has been paid, as long as the interest rate doesn't change.

### Fixed Payment Bond

A **Fixed Payment Bond** makes payments of the same size for a set number of years, with no large payment at the end. Mortgages, car loans and home equity lines of credit work this way.

Suppose you will pay $5,000 a year for 4 years, starting one year from today, at a 5% discount rate. How much will you receive today?

$$
\text{Loan Today} = \frac{\$5{,}000}{1.05} + \frac{\$5{,}000}{1.05^2} + \frac{\$5{,}000}{1.05^3} + \frac{\$5{,}000}{1.05^4} = \$17{,}729.75
$$

You would receive $17,729.75 today and repay $20,000 over 4 years, just like a car loan. Now suppose someone buys this same loan one day before the first payment, about a year from now. Every payment is a year closer, and the first one is paid right away.

$$
\text{Bond Price} = \$5{,}000 + \frac{\$5{,}000}{1.05} + \frac{\$5{,}000}{1.05^2} + \frac{\$5{,}000}{1.05^3} = \$18{,}616.24
$$

The price of a bond is very sensitive to when its payments are made.

### Consol

A **Consol**, also called a perpetuity, pays the same amount every year forever. It is like a fixed payment bond that never ends, and it is the least common type of bond. Its present value has a simple formula.

$$
\text{Present Value} = \frac{\text{Payment}}{\text{Interest Rate}}
$$

If a consol pays $200 a year and the interest rate is 4%, it is worth $$\$200 / 0.04 = \$5{,}000$$.

No one can actually owe someone payments forever, so why learn consols? They are very useful for retirement planning. Suppose you want to live off $80,000 a year in retirement and expect to earn a 4% return. How much do you need when you retire?

$$
\text{Present Value} = \frac{\$80{,}000}{0.04} = \$2{,}000{,}000
$$

If you treated retirement as a 50-year fixed payment bond instead, you would need $1,718,574.77. You don't know how long you will live in retirement, so planning for payments forever is safer, and it's much easier to calculate. If you are 25 and plan to retire at 60, how much do you need to invest today?

$$
\text{Present Value} = \frac{\$2{,}000{,}000}{1.04^{35}} = \$506{,}830.94
$$

## Bond Market

There are two ways to draw the bond market. They look different, but they show the same market and always give the same answers.

<figure class="wide"><img src="/images/money-and-banking/bonds/ch-two-versions.svg" alt="Two versions of the bond market side by side. In the loanable funds version, the vertical axis is the interest rate, supply is savers and demand is borrowers, crossing at I star and Q star. In the goods market version, the vertical axis is the price of bonds, supply is borrowers and demand is savers, crossing at P star and Q star."></figure>

**The loanable funds version** is the loanable funds market from {% include money-and-banking/chapter page="money-and-markets" %}. What is traded is money. Savers supply money by buying bonds, borrowers demand money by issuing bonds, and the price is the interest rate.

**The goods market version** treats the bond itself as the good. Borrowers create bonds and sell them, so they are the supply. Savers buy bonds, so they are the demand. The price is the price of a bond.

| | Loanable Funds Version | Goods Market Version |
|:---|:---|:---|
| What is traded | Money | Bonds |
| Vertical axis | Interest rate | Bond price |
| Savers | Supply | Demand |
| Borrowers | Demand | Supply |
{: .narrow}

Only two things change between the versions, and both come from what a bond is.

1. **Savers and borrowers switch sides.** Buying a bond is lending money, and selling a bond is borrowing money. A saver who supplies $1,000 of loanable funds is the same person as a saver who demands one $1,000 bond.
2. **The vertical axis flips.** Interest rates and bond prices move in opposite directions, so a higher interest rate in one version is a lower bond price in the other.

Because of this, every change shows up in both versions as a mirror image. Suppose the government borrows more by issuing more bonds. In the loanable funds version, borrowers want more money, so demand increases and the interest rate rises. In the goods market version, borrowers sell more bonds, so supply increases and the price of bonds falls. A lower bond price is a higher interest rate, so both versions say the same thing. The quantity increases in both, since more money is borrowed through more bonds.

<figure class="wide"><img src="/images/money-and-banking/bonds/ch-government-borrowing.svg" alt="The government borrows more, shown in both versions. In the loanable funds version, demand shifts right to D prime, the interest rate rises from I star to I prime, and quantity rises from Q star to Q prime. In the goods market version, supply shifts right to S prime, the price falls from P star to P prime, and quantity rises from Q star to Q prime."></figure>

So why use the goods market version? Because bonds are bought and sold like goods. Bonds last a long time and are often sold many times before they mature. In the secondary market, the person selling a bond isn't a borrower at all. It's a saver who bought the bond earlier and wants their money back now. The goods market version handles this naturally: someone is selling a good. It also matches how bonds are actually quoted, by price, and how we calculated their value in this chapter. When the price of a bond falls, investors are more likely to buy it and less likely to sell it, just like any other good. From here on, we use the goods market version.

### Supply Shifters

Four things shift the supply of bonds.

1. **Government borrowing.** The federal government is the one borrower big enough to move the entire bond market on its own, with tens of trillions of dollars in bonds. When it issues more bonds, supply increases. The price of bonds falls, interest rates rise, and the quantity increases, as in the graph above.
2. **Business conditions.** When the economy is good, or people think it is improving, businesses borrow more to grow, so they issue more bonds and supply increases. This can become a self-fulfilling prophecy.
3. **Anticipated inflation.** When borrowers expect higher inflation, the money they pay back in the future will be worth less, so borrowing today looks cheaper. Businesses issue more bonds, and supply increases. The longer the bond, the more its value depends on inflation.
4. **Expected interest rates.** If borrowers expect interest rates to rise, they want to borrow now before it gets more expensive, so supply increases. This is also a self-fulfilling prophecy, since the extra borrowing pushes interest rates up.

In each case where supply increases, the price of bonds falls, interest rates rise, and the quantity increases.

<figure><img src="/images/money-and-banking/bonds/ch-supply-increase.svg" alt="Bond market with an increase in supply. S shifts right to S prime, the price falls from P star to P prime, and quantity rises from Q star to Q prime."></figure>

### Demand Shifters

Five things shift the demand for bonds.

1. **Wealth.** When wealth increases, the demand for bonds as a whole increases, but not for every type of bond.
   - **Municipal Bonds** are issued by governments below the federal level, and their interest isn't subject to income taxes. When income increases, people pay higher tax rates, so the tax savings are worth more and the demand for municipal bonds increases.
   - **Corporate Bonds** are issued by corporations, and their interest is always subject to income taxes. They usually have a lower price and a higher interest rate than municipal bonds with the same risk. When income increases, the demand for corporate bonds decreases.
2. **Expected inflation.** When savers expect higher inflation, the bond's future payments will be worth less, so demand decreases. Since higher expected inflation also increases supply, the price of bonds falls and interest rates rise, but the effect on quantity is unknown.

   <figure><img src="/images/money-and-banking/bonds/ch-inflation-increase.svg" alt="Bond market when expected inflation rises. Supply shifts right to S prime and demand shifts left to D prime. The price falls from P star to P prime, and the quantity stays at Q star."></figure>

3. **Returns relative to other investments.** If savers expect interest rates to fall, bond prices are expected to rise, so they buy bonds now. Demand increases. Other investments matter too: if stocks, real estate or even foreign stock markets are expected to earn more, bonds look worse by comparison, and demand decreases.
4. **Risk relative to other investments.** People are risk averse. When bonds become riskier, or people think they will, demand decreases. When other investments become riskier, bonds look safer, and demand increases. During COVID, stocks became much more volatile, so the demand for bonds increased.
5. **Liquidity relative to other investments.** People prefer assets they can sell quickly. If the stock market closed on Fridays, stocks would be less liquid, bonds would look more liquid by comparison, and the demand for bonds would increase. This is probably the least important factor.

When demand increases, the price of bonds rises, interest rates fall, and the quantity increases.

<figure><img src="/images/money-and-banking/bonds/ch-demand-increase.svg" alt="Bond market with an increase in demand. D shifts right to D prime, the price rises from P star to P prime, and quantity rises from Q star to Q prime."></figure>

## Key Terms

{% include money-and-banking/key-terms/bonds.md %}

## Practice Problems

{% include money-and-banking/problems/bonds.md %}
