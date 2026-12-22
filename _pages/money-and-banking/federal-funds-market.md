---
title: "Federal Funds Market"
permalink: /money-and-banking/federal-funds-market/
---

{% include money-and-banking/toc %}

The federal funds rate is at the center of monetary policy. This chapter uses supply and demand to show how it is set, how the Fed moves it, and why it affects every other interest rate in the economy.

## Setup

The federal funds market is where banks lend reserves to each other overnight. It looks like the loanable funds market, with one unusual feature: banks are on both sides. Supply comes from savers, the banks with excess reserves that they are willing to lend to other banks. Demand comes from borrowers, the banks that need reserves or want to borrow so they can lend more to their customers.

The Fed doesn't choose the federal funds rate, but it sets both a price ceiling and a price floor, which gives it a lot of control over it. In both cases, the Fed offers banks a deal that is at least as flexible as dealing with another bank, so no bank will accept a worse rate from another bank.

The discount rate is the price ceiling. Banks can borrow as much as they want from the Fed, whenever they want, at the discount rate. A bank would never pay another bank more than that, so banks borrow nothing from other banks when the federal funds rate is above the discount rate. The demand curve starts at the discount rate.

The interest on reserves is the price floor. Banks can keep as much as they want at the Fed, earn the interest on reserves with no risk, and withdraw it whenever they want. A bank would never lend to another bank for less than that, so banks lend nothing to other banks when the federal funds rate is below the interest on reserves. The supply curve starts at the interest on reserves.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-ffm.svg" alt="Federal funds market. Demand starts at the discount rate and slopes down. Supply starts at the interest on reserves and slopes up. They cross at FFR star and Q star, between the DR and IOR lines."></figure>

The federal funds rate can be anything between the interest on reserves and the discount rate.

## Surplus and Shortage

Sometimes supply and demand don't cross between the floor and the ceiling, so either the IOR or the DR binds.

**Surplus.** When banks want to lend much more than other banks want to borrow, supply doesn't cross demand above the interest on reserves. The floor binds, and the federal funds rate equals the interest on reserves. The extra reserves that aren't lent to other banks ($$Q^S - Q^D$$) are kept at the Fed. This has been as much as $1 trillion in the past.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-surplus.svg" alt="Surplus in the federal funds market. Supply starts far to the right, so it does not cross demand above the interest on reserves. The federal funds rate equals the IOR, with quantity demanded Q D less than quantity supplied Q S."></figure>

**Shortage.** When banks want to borrow much more than other banks want to lend, demand doesn't cross supply below the discount rate. The ceiling binds, and the federal funds rate equals the discount rate. The extra reserves that banks can't borrow from each other ($$Q^D - Q^S$$) are borrowed from the Fed. This is extremely rare since banks hardly ever borrow from the Fed directly.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-shortage.svg" alt="Shortage in the federal funds market. Demand starts far to the right, so it does not cross supply below the discount rate. The federal funds rate equals the DR, with quantity supplied Q S less than quantity demanded Q D."></figure>

In the federal funds market, supply and demand almost always shift at the same time, since the same banks are on both sides. Suppose mortgages suddenly become much more profitable. Banks want to use their excess reserves for mortgages instead of lending them to other banks, so supply decreases. Banks also want to borrow more from other banks so they can make more mortgages, so demand increases. The federal funds rate rises. The quantity could go up, go down or stay the same. This is the **Law of Concurrent Shifts**: when supply and demand both shift, we can know what happens to either the price (here, the interest rate) or the quantity, but not both.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-concurrent.svg" alt="Supply decreases and demand increases in the federal funds market. S shifts left to S prime and D shifts right to D prime. The federal funds rate rises from FFR star to FFR prime, still below the discount rate, and the quantity stays at Q star."></figure>

If all consumer lending suddenly became much more profitable, the shifts could be big enough to push the federal funds rate all the way up to the discount rate.

## Increasing the Money Supply

{% include money-and-banking/chapter page="monetary-policy" %} covered the three ways the Fed increases the money supply. Here is what each one looks like in the federal funds market.

**Open market purchases and lowering the required reserve rate.** Both give banks excess reserves. Banks with extra reserves want to lend more to other banks, so supply increases. Banks that were short now need to borrow less, so demand decreases. The federal funds rate falls. If the shifts are big enough, it falls all the way to the interest on reserves.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-increase.svg" alt="Increasing the money supply in the federal funds market. S shifts right to S prime and D shifts left to D prime. The federal funds rate falls from FFR star to FFR prime, still above the interest on reserves, and the quantity stays at Q star."></figure>

**Lowering the discount rate below the federal funds rate.** The ceiling now binds, so the federal funds rate falls to the new discount rate. Banks want to borrow more than other banks want to lend ($$Q^D > Q^S$$), and the rest is borrowed from the Fed.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-lower-dr.svg" alt="Lowering the discount rate below the federal funds rate. The new discount rate DR prime is below FFR star, so the federal funds rate falls to DR prime. At that rate, quantity supplied Q S is less than quantity demanded Q D."></figure>

Either way, a lower federal funds rate makes banks lend more aggressively, and the money supply increases a lot.

## Decreasing the Money Supply

**Open market sales.** Suppose the discount rate is 6%, the federal funds rate is 4%, and the interest on reserves is 2%. The Fed sells bonds, and banks are left with fewer excess reserves. Banks lend less to other banks, so supply decreases. Banks that are now short of reserves need to borrow more, so demand increases. The federal funds rate rises, here from 4% to 5%. If the shifts are big enough, it rises all the way to the discount rate.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-decrease.svg" alt="Open market sales in the federal funds market. S shifts left to S prime and D shifts right to D prime. The federal funds rate rises from 4 percent to 5 percent, below the 6 percent discount rate and above the 2 percent interest on reserves."></figure>

**Raising the interest on reserves above the federal funds rate.** The floor now binds, so the federal funds rate rises to the new interest on reserves. Banks want to lend more than other banks want to borrow ($$Q^S > Q^D$$), and the rest is kept at the Fed.

<figure><img src="/images/money-and-banking/federal-funds-market/ch-raise-ior.svg" alt="Raising the interest on reserves above the federal funds rate. The new interest on reserves IOR prime is above FFR star, so the federal funds rate rises to IOR prime. At that rate, quantity demanded Q D is less than quantity supplied Q S."></figure>

Either way, a higher federal funds rate makes banks skittish, and the money supply decreases a lot.

## Federal Funds Rate Drives All Rates

Lending to another bank overnight is almost risk-free, and the money comes back right away. Lending to a customer is different. It comes with three kinds of risk.

1. **Inflation Risk** is the risk that the inflation rate changes. If inflation rises, the money the bank gets back is worth less than expected. Banks prefer steady inflation.
2. **Interest Rate Risk** is the risk that interest rates change. Suppose a bank gives you a 30-year mortgage at 3%, and then rates rise to 6%. The bank is stuck earning 3% for 30 years when it could be earning 6%. If rates fall instead, you can refinance at the lower rate, and the bank loses its good deal.
3. **Default Risk** is the risk that the borrower doesn't pay back the full loan plus interest. It grows with the length of the loan, since the next 30 years are much less certain than the next 5.

Banks will never lend to you at the federal funds rate. They charge extra for the risk and for waiting to be paid back.

- The **Risk Premium** is extra interest that covers inflation risk, interest rate risk and default risk.
- The **Liquidity Premium** is extra interest for waiting to be paid back. A car loan lasts a few years, but a mortgage can last 30.

Suppose the federal funds rate is 4%, the risk premium on a mortgage is 2.5%, and the liquidity premium is 1%.

$$
\begin{aligned}
\text{Mortgage Rate} &= \text{FFR} + \text{Risk Premium} + \text{Liquidity Premium}\\
    &= 4\% + 2.5\% + 1\%\\
    &= 7.5\%
\end{aligned}
$$

If the federal funds rate rises to 5%, the mortgage rate rises to 8.5%. Every loan works this way, so when the federal funds rate rises or falls, so do the rates on all consumer loans.

The same is true for savings. You can withdraw money from your savings account at any time, but the bank still uses your money and pays you less than it could get by lending to other banks. Suppose the liquidity premium on a savings account is 1.5%.

$$
\begin{aligned}
\text{Savings Account Rate} &= \text{FFR} - \text{Liquidity Premium}\\
    &= 4\% - 1.5\%\\
    &= 2.5\%
\end{aligned}
$$

If the federal funds rate rises to 5%, the savings account rate rises to 3.5%. A bank will never pay you more than the federal funds rate, so it is a ceiling on the interest rates of bank accounts.

The federal funds rate drives every interest rate in the economy. When the Fed chooses a federal funds rate, it is effectively choosing the interest rate on every bank account and loan, so it has a lot to think about.

## Key Terms

{% include money-and-banking/key-terms/federal-funds-market.md %}

## Practice Problems

{% include money-and-banking/problems/federal-funds-market.md %}
