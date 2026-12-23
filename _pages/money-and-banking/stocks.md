---
title: "Stocks"
permalink: /money-and-banking/stocks/
---

{% include money-and-banking/toc %}

Stocks are the other main way businesses raise money, and like bonds, their value comes from future payments. This chapter covers how to value a single stock and how we track the stock market as a whole.

A **Stock** is ownership in a company. If a company has 100 shares and you own 1, you own 1% of the company and get 1% of its profits. If the company earns $50,000 in profit this year, you receive $500. Shareholders are **Residual Claimants**, paid only after everyone else, including employees, lenders and the government, so they get a share of the profits, not the sales. Shareholders also have **Limited Liability**, meaning the most they can lose is what they paid for the stock. If the company is sued or can't pay its debts, no one can come after your house or savings.

Not every company sells stock. Small businesses typically don't, but large companies do. The first time a company sells shares to the public is its **Initial Public Offering (IPO)**. Companies sell stock to raise money to invest in the business, and they have two ways to raise money:

- **Debt Financing**: the company issues bonds and pays the money back later.
- **Equity Financing**: the company sells pieces of itself as stock and gives up a share of its future profits.

After the IPO, shares trade on the secondary market, just like bonds. A company can only have one IPO, so almost all stock trading happens on the secondary market, and the company receives no money from it.

## Stock Market Indexes

A stock market index tracks a group of stocks to measure how the stock market is doing. The two best-known indexes weight their companies in different ways.

### Price-Weighted

The **Dow Jones Industrial Average (Dow)** tracks 30 of the largest corporations in the US, chosen to represent the major sectors of the economy. Companies can be added or dropped. The Dow is a **Price-Weighted Index**, so each company's share of the index depends on its share price.

$$
\text{Share of Index} = \frac{\text{Share Price}}{\text{Sum of All Share Prices}}
$$

Suppose an index has only two companies. Company A's stock is $40 a share and Company B's stock is $160 a share.

$$
\begin{aligned}
\text{Company A} &= \frac{\$40}{\$40 + \$160} = 20\%\\[1ex]
\text{Company B} &= \frac{\$160}{\$40 + \$160} = 80\%
\end{aligned}
$$

Company B makes up four times as much of the index as Company A, only because its share price is higher. But a share price alone says nothing about how big a company is. A company can have any number of shares, and the more shares it has, the lower its share price. Think of a pizza: cutting it into 8 small slices or 4 large ones doesn't change how much pizza there is. Suppose Company A has 2 billion shares and Company B has 400 million shares. Company A is worth $80 billion and Company B is worth $64 billion, so the bigger company counts for less of the index.

This matters when share prices change. A price-weighted index treats a 10% gain for a small company with a high share price as a bigger deal than a 10% gain for a huge company with a low share price. When the Dow rises 1%, you can't tell whether the stock market did well or one company with a high share price had a good day. This makes the Dow nearly useless as a measure of the stock market.<sup class="fn-ref" id="fnref-1"><a href="#fn-1" aria-label="Footnote 1">1</a></sup>

### Value-Weighted

The **Standard & Poor's 500 (S&P 500)** tracks the 500 largest companies in the US, measured by their total value. It is the most common index in the US, and companies come in and out as their values change. As of 2027, these 500 companies make up about 80% of the total value of the US stock market. The S&P 500 is a **Value-Weighted Index**, so each company's share of the index depends on its **Market Capitalization**, the total value of all its shares.

$$
\text{Market Cap} = \text{Share Price} \times \text{Shares Outstanding}
$$

$$
\text{Share of Index} = \frac{\text{Market Cap}}{\text{Sum of All Market Caps}}
$$

Using the same two companies:

$$
\begin{aligned}
\text{Company A} &= \frac{\$80 \text{ billion}}{\$80 \text{ billion} + \$64 \text{ billion}} = 55.6\%\\[1ex]
\text{Company B} &= \frac{\$64 \text{ billion}}{\$80 \text{ billion} + \$64 \text{ billion}} = 44.4\%
\end{aligned}
$$

Now the bigger company counts for more, and a company's share of the index is no longer arbitrary. When the S&P 500 rises 1%, the total value of these 500 companies rose 1%.

An **Index Fund** is a collection of stocks chosen by fixed rules rather than by a person picking stocks. S&P 500 index funds are very common and very good investments. They buy nearly the whole stock market, with more of your money in the largest companies.

## Value of Stocks

Stocks provide value in two ways.

1. **Price increases.** The share price changes with demand and supply. Demand changes when people believe the company will become more or less profitable in the future. Supply changes when a company buys back its own stock, which raises the price of the remaining shares, or splits its stock, giving shareholders more shares for each one they had and lowering the share price. Neither changes the total value of the company, only the price of a share.
2. **Dividends** are profits paid out to shareholders, and they are often underrated. A company can do three things with its profits. It can reinvest them in the business, hopefully making it more profitable and raising the share price. It can buy back shares, raising the price of the remaining shares, which is becoming more common and can be taxed more favorably than dividends. Or it can pay them out as dividends, which established companies almost always do.

The value of a stock combines both. Its price today is the present value of next year's dividend plus the present value of its price next year.

$$
P_0 = \frac{D_1}{1+i} + \frac{P_1}{1+i}
$$

Here $$P_0$$ is the price today, $$P_1$$ is the price in one year, $$D_1$$ is the dividend in one year, and $$i$$ is the interest rate or desired rate of return. Suppose a stock will pay a $4 dividend next year and sell for $90, and the interest rate is 6%.

$$
\begin{aligned}
P_0 &= \frac{\$4}{1.06} + \frac{\$90}{1.06}\\[1ex]
    &= \$3.77 + \$84.91\\[1ex]
    &= \$88.68
\end{aligned}
$$

But what determines the price next year? The same thing: the dividend and price the year after.

$$
P_1 = \frac{D_2}{1+i} + \frac{P_2}{1+i}
$$

Substituting this into the first equation, and doing the same for every year after, shows that the price today is the present value of all future dividends.

$$
P_0 = \frac{D_1}{1+i} + \frac{D_2}{(1+i)^2} + \frac{D_3}{(1+i)^3} + \frac{D_4}{(1+i)^4} + \dots
$$

If you plan to sell the stock in $$n$$ years, its value is the present value of the dividends until then, plus the present value of the price you sell it for.

$$
P_0 = \frac{D_1}{1+i} + \dots + \frac{D_n}{(1+i)^n} + \frac{P_n}{(1+i)^n}
$$

Either way, the value of a stock today depends entirely on expected future dividends and prices. We say the stock market is forward looking. This is why a company that isn't profitable yet can have a high share price, and why the stock market is not a measure of the economy today but of what people expect in the future.

## Dividend Discount Model

No one knows future dividends, but we can estimate how fast they will grow. If $$D_0$$ is the dividend today and $$g$$ is the growth rate of dividends, the dividend next year is

$$
D_1 = D_0 (1+g)
$$

and following the same pattern, the dividend in $$n$$ years is

$$
D_n = D_0 (1+g)^n
$$

Suppose a stock pays the same dividend forever, $60 a year, and the interest rate is 4%. This is a consol from {% include money-and-banking/chapter page="bonds" %}, so its price is easy to find.

$$
P_0 = \frac{\text{Payment}}{i^*} = \frac{\$60}{0.04} = \$1{,}500
$$

Here $$i^*$$ is the risk-free interest rate. Dividends usually grow, though. When dividends grow at rate $$g$$ forever, the price is

$$
P_0 = \frac{D_0(1+g)}{i^* - g} = \frac{D_1}{i^* - g}
$$

This is the **Dividend Discount Model**. Suppose a company pays a $1.50 dividend today, dividends grow 3% a year, and the risk-free interest rate is 5%.

$$
P_0 = \frac{\$1.50 \times 1.03}{0.05 - 0.03} = \frac{\$1.545}{0.02} = \$77.25
$$

The formula only works when $$i^*$$ is greater than $$g$$, which is normally true in the real world. If $$g$$ equaled $$i^*$$, the price would be infinite, and if $$g$$ were greater than $$i^*$$, the price would be negative, which makes no sense.

## Stocks and Risk

Up to this point in the chapter, we have ignored risk. Every price we calculated assumed people are risk neutral, so it is really the most anyone would ever be willing to pay for these stocks. In reality, people are risk averse, and stocks are risky. Shareholders are residual claimants, so there may be no profits left over for them. Investors must be paid for taking on this risk, so they pay less than the prices we found. We add a risk premium to the dividend discount model.

$$
P_0 = \frac{D_0(1+g)}{i^* + rp - g}
$$

Here $$i^*$$ is the risk-free interest rate, which we can find from government bonds, and $$rp$$ is the risk premium, the extra return investors require for the risk of this stock. If $$i^* = 5\%$$ and an investor wants a 9% return, the risk premium is 4%.

Go back to the company from the last section, with a $1.50 dividend today, 3% dividend growth and a 5% risk-free interest rate. Now investors require a 4% risk premium.

$$
P_0 = \frac{\$1.50 \times 1.03}{0.05 + 0.04 - 0.03} = \frac{\$1.545}{0.06} = \$25.75
$$

Ignoring risk, the stock was worth $77.25. Once investors are paid for risk, it is worth $25.75, about a third as much. Risk is a big part of what a stock is worth.

All of this is an estimate. There is no perfect way to value an asset, and every method relies on assumptions. But since a stock's value comes from all of its future dividends, a few reasonable assumptions give us a reasonable price.

## Footnotes

<ol class="footnotes-list">
<li id="fn-1">Even the people who run the Dow agree. John Prestbo, longtime editor of the Dow Jones Indexes and chair of the committee that oversees the Dow, told <a href="https://www.cbsnews.com/news/the-silliness-of-the-dow-jones-industrial-average/">CBS News</a> that Charles Dow used price weighting only because it was the only measure available every day in the 1880s, and agreed that a total stock market index is a better measure of US stocks. When <a href="https://www.npr.org/transcripts/508261371">NPR's Planet Money</a> asked how often he checks the Dow, he answered, "Not every day, and I'm one of the people responsible for it." <a href="#fnref-1" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>
</ol>

## Key Terms

{% include money-and-banking/key-terms/stocks.md %}

## Practice Problems

{% include money-and-banking/problems/stocks.md %}
