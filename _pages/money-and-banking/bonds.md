---
title: "Bonds"
permalink: /money-and-banking/bonds/
---

{% include money-and-banking/toc %}

Bonds are one of the main ways governments and businesses borrow money. This chapter covers how bonds work, the main types of bonds, and the market where they are bought and sold, giving us the tools to understand why bonds matter so much to the economy.

## Characteristics

A **Bond** is a promise of future payments. It works like an IOU: the borrower receives money today and promises to pay it back, with interest, later.

Bonds are generally seen as fairly safe and trade in two markets. New bonds are issued in the **Primary Market**, where the borrower receives money today in exchange for the promise of future payments. Existing bonds are sold by whoever holds them in the **Secondary Market**, where the buyer receives all of the bond's remaining payments.

What is a bond worth? Its fair price is the present value of all of its payments. Suppose a bond pays $800 a year for the next two years and the interest rate is 5%.

$$
\begin{aligned}
\text{Fair Price} &= \frac{\$800}{1.05} + \frac{\$800}{1.05^2}\\
    &= \$761.90 + \$725.62\\
    &= \$1{,}487.53
\end{aligned}
$$

If this bond sells for less than $1,487.53, it's a good deal, and people will buy it. If someone tries to sell it for more, no one will buy it. Trading pushes its price toward its equilibrium price of $1,487.53.

A few terms describe every bond.

- **Face Value**, also called par value, is the amount borrowed when the bond is issued. Most bonds have a $1,000 face value.
- The **Coupon Rate** is the yearly interest paid on the face value. A bond with a $1,000 face value and an 8% coupon rate pays an $80 coupon payment every year until maturity.

  $$
  \text{Coupon Payment} = \text{Coupon Rate} \times \text{Face Value}
  $$

- **Maturity** is the date when the face value is repaid and the bond ends. It can be a few weeks away or 30 years away. At maturity, the borrower pays the last coupon payment and the face value, so the bond above pays $1,080 in its final year.
- The **Bond Price** is what the bond is actually worth today: the present value of its coupons and face value.
- The **Discount Rate** is the return an investor could earn on another investment with similar risk, also called the prevailing interest rate. This is a different discount rate from the one the Fed charges banks in {% include money-and-banking/chapter page="monetary-policy" %}.

Comparing the coupon rate to the discount rate tells you how the bond's price compares to its face value.

1. When the coupon rate equals the discount rate, the price equals the face value. The bond pays the prevailing interest rate, which is why a new bond sells for its face value.
2. When the coupon rate is greater than the discount rate, the price is greater than the face value. The bond pays more than you could get elsewhere and sells at a premium.
3. When the coupon rate is less than the discount rate, the price is less than the face value. You could buy a new bond with a higher coupon rate for its face value instead, so the bond sells at a discount.

This means that when the discount rate increases, the price of every existing bond decreases, so interest rates and bond prices have a negative relationship.

Suppose a bond has a $2,000 face value, 4 years to maturity, a 5% coupon rate, and a 3% discount rate. It pays a $100 coupon each year, plus the $2,000 face value at maturity.

$$
\begin{aligned}
\text{Bond Price} &= \frac{\$100}{1.03} + \frac{\$100}{1.03^2} + \frac{\$100}{1.03^3} + \frac{\$2{,}100}{1.03^4}\\
    &= \$97.09 + \$94.26 + \$91.51 + \$1{,}865.82\\
    &= \$2{,}148.68
\end{aligned}
$$

The price is above the $2,000 face value, since the coupon rate is greater than the discount rate.

Now suppose a bond has a $1,000 face value, 20 years to maturity, a 0% coupon rate, and a 4% discount rate. Should you buy it for $470?

$$
\text{Bond Price} = \frac{\$1{,}000}{1.04^{20}} = \$456.39
$$

No. The bond is worth $456.39, less than its $470 price.

## Types

There are four types of bonds.

### Zero Coupon Bond

A **Zero Coupon Bond** makes one payment at maturity and no coupon payments along the way. It is the simplest type of bond. US government savings bonds and loans to friends and family work this way.

Suppose you will pay a lender $5,000 in 6 years and the discount rate is 4%. How much can you sell this bond for today?

$$
\text{Bond Price} = \frac{\$5{,}000}{1.04^6} = \$3{,}951.57
$$

To get $3,951.57 today, you have to pay back $5,000 in 6 years. Now suppose someone buys this bond for $3,951.57, and 2 years later the interest rate is 7%.

$$
\text{Bond Price} = \frac{\$5{,}000}{1.07^4} = \$3{,}814.48
$$

The price fell, even though the bond is 2 years closer to maturity, because the interest rate rose. The price the buyer originally paid is irrelevant to the current price. If the interest rate had stayed at 4% instead, the price would have risen.

$$
\text{Bond Price} = \frac{\$5{,}000}{1.04^4} = \$4{,}274.02
$$

As long as the interest rate doesn't change, a bond's price rises as it gets closer to maturity, since you are closer to getting your money back.

### Coupon Bond

A **Coupon Bond** pays coupons every year based on the coupon rate when it was issued, then repays the face value at maturity. Corporate bonds and some government bonds work this way. When a coupon bond is issued, the coupon rate is the discount rate, so its price equals its face value.

Suppose you borrow $8,000 today at a 6% coupon rate for 4 years. You pay $480 at the end of each of the first three years and $8,480 at the end of the fourth.

$$
\text{Bond Price} = \frac{\$480}{1.06} + \frac{\$480}{1.06^2} + \frac{\$480}{1.06^3} + \frac{\$8{,}480}{1.06^4} = \$8{,}000
$$

If the price were anything other than $8,000, one side would be getting a bad deal. Now the bond moves to the secondary market. What is it worth 3 months later, if the discount rate stays at 6%? Every payment is now 3 months closer.

$$
\begin{aligned}
\text{Bond Price} &= \frac{\$480}{1.06^{0.75}} + \frac{\$480}{1.06^{1.75}} + \frac{\$480}{1.06^{2.75}} + \frac{\$8{,}480}{1.06^{3.75}}\\
    &= \$459.47 + \$433.47 + \$408.93 + \$6{,}815.52\\
    &= \$8{,}117.39
\end{aligned}
$$

The price of a coupon bond rises until each coupon is paid, then drops back down once the coupon has been paid, as long as the interest rate doesn't change.

<figure class="wide"><img src="/images/money-and-banking/bonds/ch-coupon-price.svg" alt="Price of the coupon bond over its 4 years. The price starts at $8,000, curves up to $8,480 just before the first coupon at 1 year, then drops back to $8,000 once the coupon is paid. The same pattern repeats at 2, 3 and 4 years, when the bond ends."></figure>

### Fixed Payment Bond

A **Fixed Payment Bond** makes payments of the same size for a set number of years, with no large payment at the end. Mortgages, car loans and home equity lines of credit work this way.

Suppose you will pay $3,000 a year for 6 years, starting one year from today, at a 4% discount rate. How much will you receive today?

$$
\text{Loan Today} = \frac{\$3{,}000}{1.04} + \frac{\$3{,}000}{1.04^2} + \dots + \frac{\$3{,}000}{1.04^6} = \$15{,}726.41
$$

You would receive $15,726.41 today and repay $18,000 over 6 years, just like a car loan. Now suppose someone buys this same loan one day before the first payment, about a year from now. Every payment is a year closer, and the first one is paid right away.

$$
\text{Bond Price} = \$3{,}000 + \frac{\$3{,}000}{1.04} + \dots + \frac{\$3{,}000}{1.04^5} = \$16{,}355.47
$$

The price of a bond is very sensitive to when its payments are made.

### Consol

A **Consol**, also called a perpetuity, pays the same amount every year forever. It is like a fixed payment bond that never ends, and it is the least common type of bond.

How can payments that never end have a price? Suppose a consol pays $150 a year and the interest rate is 6%. Its price is the present value of every payment.

$$
\text{Present Value} = \frac{\$150}{1.06} + \frac{\$150}{1.06^2} + \frac{\$150}{1.06^3} + \dots
$$

Each payment is worth less than the one before it, and payments far in the future are worth almost nothing today. The table shows the present value of single payments and the total present value of all payments up to that year.

| Year | Present Value of That Payment | Total Present Value So Far |
|:---:|---:|---:|
| 1 | $141.51 | $141.51 |
| 10 | $83.76 | $1,104.01 |
| 25 | $34.95 | $1,917.50 |
| 50 | $8.14 | $2,364.28 |
| 100 | $0.44 | $2,492.63 |
| 200 | $0.00 | $2,499.98 |
{: .narrow}

Adding more payments raises the total by less and less, so the price approaches a limit. That limit has a simple formula.

$$
\text{Present Value} = \frac{\text{Payment}}{\text{Interest Rate}}
$$

This consol is worth $$\$150 / 0.06 = \$2{,}500$$, the number the table approaches.

No one can actually owe someone payments forever, so why learn consols? They are very useful for retirement planning. Suppose you want to live off $90,000 a year in retirement and expect to earn a 6% return. How much do you need when you retire?

$$
\text{Present Value} = \frac{\$90{,}000}{0.06} = \$1{,}500{,}000
$$

If you treated retirement as a 40-year fixed payment bond instead, you would need $1,354,166.72. You don't know how long you will live in retirement, so planning for payments forever is safer, and it's much easier to calculate. If you are 30 and plan to retire at 65, how much do you need to invest today?

$$
\text{Present Value} = \frac{\$1{,}500{,}000}{1.06^{35}} = \$195{,}157.83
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

1. **Savers and borrowers switch sides.** Buying a bond is lending money, and selling a bond is borrowing money. A saver who supplies $2,000 of loanable funds is the same person as a saver who demands one $2,000 bond.
2. **The vertical axis flips.** As previously shown, interest rates and bond prices move in opposite directions, so a higher interest rate in one version is a lower bond price in the other.

Because of this, every change shows up in both versions as a mirror image. Suppose the government borrows more by issuing more bonds. In the loanable funds version, borrowers want more money, so demand increases and the interest rate rises. In the goods market version, borrowers sell more bonds, so supply increases and the price of bonds falls. A lower bond price is a higher interest rate, so both versions say the same thing. The quantity increases in both, since more money is borrowed through more bonds.

<figure class="wide"><img src="/images/money-and-banking/bonds/ch-government-borrowing.svg" alt="The government borrows more, shown in both versions. In the loanable funds version, demand shifts right to D prime, the interest rate rises from I star to I prime, and quantity rises from Q star to Q prime. In the goods market version, supply shifts right to S prime, the price falls from P star to P prime, and quantity rises from Q star to Q prime."></figure>

So why use the goods market version? Because bonds are bought and sold like goods. Bonds last a long time and are often sold many times before they mature. In the secondary market, the person selling a bond isn't a borrower at all. It's a saver who bought the bond earlier and wants their money back now. The goods market version handles this naturally: someone is selling a good. It also matches how bonds are actually quoted, by price, and how we calculated their value in this chapter. When the price of a bond falls, investors are more likely to buy it and less likely to sell it, just like any other good. From here on, we focus on the goods market version.

### Supply Shifters

Four things shift the supply of bonds.

1. **Government borrowing.** The federal government is the only borrower big enough to move the entire bond market on its own, with tens of trillions of dollars in bonds. When it issues more bonds, supply increases. The price of bonds falls, interest rates rise, and the quantity increases, as in the graph above.
2. **Business conditions.** When the economy is good, or people think it is improving, businesses borrow more to grow, so they issue more bonds and supply increases. This can become a self-fulfilling prophecy since it stimulates the economy.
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

3. **Returns relative to other investments.** If savers expect interest rates to fall, bond prices are expected to rise, so they buy bonds now. Demand increases since they now look relatively more attractive to an investor than other investment options. Other investments matter too: if stocks, real estate or even foreign stock markets are expected to earn more, bonds look worse by comparison, and demand decreases.
4. **Risk relative to other investments.** People are risk averse. When bonds become riskier, or people think they will, demand decreases. When other investments become riskier, bonds look safer, and demand increases. During COVID, stocks became much more volatile, so the demand for bonds increased.
5. **Liquidity relative to other investments.** People prefer assets they can sell quickly. If the stock market closed on Fridays, stocks would be less liquid, bonds would look more liquid by comparison, and the demand for bonds would increase. This is probably the least important factor.

When demand increases, the price of bonds rises, interest rates fall, and the quantity increases.

<figure><img src="/images/money-and-banking/bonds/ch-demand-increase.svg" alt="Bond market with an increase in demand. D shifts right to D prime, the price rises from P star to P prime, and quantity rises from Q star to Q prime."></figure>

## Key Terms

{% include money-and-banking/key-terms/bonds.md %}

## Practice Problems

{% include money-and-banking/problems/bonds.md %}
