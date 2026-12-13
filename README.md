# ECO346-A2-FA24-BED-003 (focus: Tunisia; others SLV, IND, COG, LUX + PAK)

Code: `code/prep.py`, `code/solve.py` (Python). Figures: `figures/\*.svg`

## Numbers

* Cross-section n = 137, panel n = 141
* Q1 world ranks of Tunisia: I1 = 89, I2 = 89, I3 = 96
* Q2 least correlated indicator: lfp\_female (mean |rho| with the other seven = 0.04)
* Q3 base year 1950; average annual growth 1950-2022 = 2.52 %
* Q4 Tunisia doubling year = 1972; SD of log GDPpc, six countries: 1950 = 0.96, 2022 = 0.91

# Written Answers

## 1\. Ranking the world three ways

**Table 1: World ranks (of 137 countries)**

|Country|I1: Arithmetic|I2: Geometric|I3: Six indicators|
|-|-|-|-|
|Tunisia|89|89|96|
|El Salvador|97|96|97|
|India|103|98|107|
|Congo, Rep.|119|119|114|
|Luxembourg|55|84|53|
|Pakistan|116|117|128|

![Figure 1: World ranks under I1, I2 and I3](https://raw.githubusercontent.com/mateencheema596-dev/ECO346-A2-FA24-BED-003/main/figures/fig1_slopegraph.svg)

**Written analysis:**

Changing the formula from arithmetic to geometric mean moved the rankings more than adding women's labour force participation. The average absolute rank change was 6 positions under I1 to I2, compared with 5 positions under I1 to I3. Luxembourg experienced the largest change under the geometric index, falling from 55th to 84th because the geometric mean penalizes countries with weaker scores in individual indicators. Most development indicators are strongly correlated, particularly GDP per capita, life expectancy, internet use and tertiary enrollment. Therefore, they capture overlapping aspects of development. Women's labour force participation is different because it has weak correlations with the other indicators. However, a single league table should not be interpreted as a complete or objective measure of a country's overall development.

**Focus country: Tunisia**

* I1: 89th
* I2: 89th
* I3: 96th

## 2\. How the indicators move together

![Figure 2a: Spearman correlation heatmap](https://raw.githubusercontent.com/mateencheema596-dev/ECO346-A2-FA24-BED-003/main/figures/fig2a_heatmap.svg)

![Figure 2b: Profiles of the six countries](https://raw.githubusercontent.com/mateencheema596-dev/ECO346-A2-FA24-BED-003/main/figures/fig2b_profiles.svg)

**Written analysis:**

Women's labour force participation is the least correlated indicator with the others. Its correlations are close to zero, suggesting that including it introduces a relatively independent dimension of development into the index. Tunisia provides an interesting departure from the general pattern. It has relatively strong scores in life expectancy, under-5 mortality and internet use, but its women's labour force participation score is considerably lower. This demonstrates that improvements in conventional development indicators do not necessarily translate into equal improvements in women's economic participation. I chose small multiples because they allow each country's six indicators to be examined independently on a common 0–1 scale. This makes individual country profiles easy to understand, although comparing one indicator across all six countries requires moving between panels.

## 3\. One country, four views: Tunisia

![Figure 3: Four views of Tunisia's GDP per capita](https://raw.githubusercontent.com/mateencheema596-dev/ECO346-A2-FA24-BED-003/main/figures/fig3_four_views.svg)

**Written analysis:**

The logarithmic scale gives a truer picture of Tunisia's economic growth. A linear scale emphasizes absolute increases and makes earlier growth appear relatively small. A logarithmic scale makes proportional changes easier to compare over time. I selected 1950 as the base year because it is the beginning of the study period. Setting 1950 equal to 100 allows subsequent GDP per capita changes to be interpreted relative to the starting point. Choosing another base year would change the index values but not the underlying growth pattern. The moving average smooths short-term fluctuations by averaging neighbouring observations, whereas the HP filter separates the long-term trend from cyclical movements. Near the end of the sample, they behave differently because the centred moving average requires future observations and consequently has missing values at the endpoint. The HP trend extends to 2022 but is affected by endpoint uncertainty.

* Base year = 1950
* Average annual growth rate = 2.52 %
* Calculation: g = \[100 × (ln(10,913.845) − ln(1,777))] / 72, the formula given in the instructions

## 4\. Our countries among the world's trajectories

![Figure 4a: GDP per capita, 141 countries](https://raw.githubusercontent.com/mateencheema596-dev/ECO346-A2-FA24-BED-003/main/figures/fig4a_spaghetti.svg)

![Figure 4b: Event time around the doubling year](https://raw.githubusercontent.com/mateencheema596-dev/ECO346-A2-FA24-BED-003/main/figures/fig4b_event_time.svg)

![Figure 4c: Sigma convergence](https://raw.githubusercontent.com/mateencheema596-dev/ECO346-A2-FA24-BED-003/main/figures/fig4c_sigma.svg)

**Written analysis:**

The six selected countries experienced modest sigma convergence between 1950 and 2022. Their standard deviation of log GDP per capita declined from 0.96 to 0.91 from 1950 to 2022, indicating a slight reduction in income differences. However, this does not establish that all countries followed the same development path. Figure 4b provides an additional perspective by aligning countries around their doubling years. Unlike Figure 4a, which uses calendar years, the event-time graph makes it easier to compare growth patterns at similar stages of economic development. It reveals differences in how countries performed before and after doubling their initial GDP per capita. An important limitation is that the analysis includes only six selected countries. These countries are not necessarily representative of the global economy, so their convergence cannot be generalized to all countries. Also, convergence in average income does not necessarily imply improvements in income equality within countries.

**Tunisia's doubling year = 1972**

**Standard deviation of log GDP per capita**

|Year|6-country sample SD|
|-|-|
|1950|0.96|
|2022|0.91|



