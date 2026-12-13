# Electric Vehicle Population Data Analysis

- Team Name: KDD16
- Names of the Contributors: Diego Rocabado, Drew Cutright, Kieran Tennyson

## Objective and Motivation

### Dataset Information
The dataset that is selected is called “Electric Vehicle Population Data”. The dataset displays the battery electric vehicles and plug-in hybrid vehicles that are registered through the Washington State Department of Licensing. The dataset is consistently updated to show the current vehicle registration information, it has been updated as of 10/14/2026. The dataset includes information on the county and state of the registered vehicle, vehicle clean fuel eligibility, electric vehicle type, year, make, and model. 

### Question 1: EV Powertrain Type vs. Population Density
> **Is there a relationship between the number of Battery Electric Vehicles and Plug-in Hybrid Electric Vehicles compared to population density?**

* **Form of Expected Answer:**  
  This question can be answered by performing a two-sample t-test and a chi-squared test. These tests will compare the population density to the number of BEVs and PHEVs within that county. The results will state whether to reject our null hypothesis that there isn’t a relationship between different types of electric vehicles and population density.

* **Potential Benefits:**  
  Since BEVs require power from the grid to charge the battery, the results from the analysis could help policymakers determine which counties need more power to support the charging load of the BEVs.

### Question 2: Model Popularity vs. Rated Electric Range
> **Is there a relationship between the most popular EV models and EV models with higher electric range?**

* **Form of Expected Answer:**  
  The answer will utilize a one-sided, two-sample t-test and a chi-squared test. The t-test will find whether the top five EV models tend to have a higher electric range compared to other electric cars. The chi-squared test will group the vehicles into three mileage bins like a short range bin, medium range bin, and long range bin. Our null hypothesis will be that range is not related to how popular a model is. If the null hypothesis is rejected, it proves that there is a correlation between electric range and model popularity.

* **Potential Benefits:**  
  This could help EV companies to determine whether range is the main driving factor behind which EVs people are buying or if other factors are more important.

### Question 3: CAFV Eligibility Distribution Across Counties
> **How are vehicles with the Clean Alternative Fuel Vehicle (CAFV) eligibility status related to the county of registration across Washington State?**

* **Form of Expected Answer:**  
  The results will be shown by performing a two-sided, two-sample t-test and a chi-squared test. The chi-squared test will find whether vehicle CAFV is dependent on location by comparing the observed number of eligible and not eligible vehicles and comparing them to expected counts that are based on state rates. The two-sided t-test will check if CAFV eligible cars have a large difference in average model year compared to non-eligible cars. If the null hypothesis is rejected, then a vehicle's CAFV status and age are tied to the county of registration.

* **Potential Benefits:**  
  The results of this question could help policymakers determine which counties an alternative fuel program could have the most effect in increasing the amount of CAFVs.

## Introduction 

We are performing an analysis of electric vehicles in Washington in order to make larger determinations about general trends in electric vehicles in the United States. By analyzing this data we can better understand the reception of EVs in the US including adoption rates, the effect of charging capabilities, and the relative growth of hybrid and full EV vehicle populations. The methods in this study are generally simple and align with common statistical practices.


## Implementation 

To find the relationship between population density and electric vehicles per person, we will refer to both data sets. We expect that higher population densities will correlate with higher electric vehicle ownership. To study this, we will bin vehicles into their corresponding regions and then bin regions into population densities. There will be three curves: region vs population density, region vs hybrid vehicles, and region vs electric vehicles. We expect that two of these curves, after being normalized, will look very similar to each other. To examine their agreement, we will run a chi-squared analysis of the population density and hybrid vehicles plots, and the population density and electric vehicles plots, and then compare chi-square values. 

We also want to examine the relationship between electric range and popular vehicles, to see if range is a contributing factor to purchasing electric vehicles. We suspect a positive correlation between the two data sets. To examine this relationship, we will bin popularity based on purchases (i.e. the number of current models) for each model. We will also bin models according to their ranges. The two graphs will include models vs. popularity, and models vs. range. These two graphs will be compared with a chi-squared analysis to see their agreement. 

Our final point is to assess the relationship between the vehicle’s CAFV eligibility and the county of registration. We suspect that certain regions contain groups of people that may be more concerned about legal aspects or motives towards ending climate change, with CAFV eligibility being an indicator. We propose that environmental concern is more centralized rather than randomly distributed throughout Washington state. To test this hypothesis, we will compare a region vs. population density graph to a region vs. vehicles with CAFV eligibility. We will take a chi-square test to either accept or reject the null hypothesis.

### Execution Plans (Metrics, Tools, and Plots)

#### Plan for Q1: EV Powertrain Type vs. Population Density
- **Metrics:** Number of BEVs by county, Number of PHEVs by county, population density by county
- **Packages:** Will need `numpy` and `pandas` to sort the data, `scipy.stats` to perform statistical analysis, and `matplotlib.pyplot` for plotting.
- **Plots:** Two histograms of the number of BEVs by county vs. county population density and the number of PHEVs by county vs. county population density.

#### Plan for Q2: Model Popularity vs. Rated Electric Range
- **Metrics:** Number of owned EVs by model and year, EV model ranges
- **Packages:** `numpy` and `pandas` for data sorting, `scipy.stats` to perform statistical analysis, and `matplotlib.pyplot` for plotting.
- **Plots:** A histogram of popularity vs. range bins.

#### Plan for Q3: CAFV Eligibility vs. County of Registration
- **Metrics:** CAFV status, County registration
- **Packages:** `numpy` and `pandas` for data sorting, `scipy.stats` to perform statistical analysis, and `matplotlib.pyplot` for plotting.
- **Plots:** A histogram of number of vehicles with CAFV status vs. county of registration.

## Results: 

### Question 1: Electric Vehicle Type vs. Population Density

#### Data Analysis

The analysis examined vehicle registrations across **39 Washington State counties** to determine whether population density is related to the distribution of electric and hybrid vehicles. The hypothesis was that electric vehicles would be more common relative to hybrid vehicles in densely populated counties, while hybrid vehicles would be more common in less populated, rural counties.

To evaluate this relationship, the ratio of electric vehicles to hybrid vehicles was calculated for each county:

$$
\text{EV-to-Hybrid Ratio}=\frac{\text{Electric Vehicles}}{\text{Hybrid Vehicles}}
$$

A ratio greater than 1 indicates that a county has more electric vehicles than hybrid vehicles, while a ratio below 1 indicates the opposite. Population density (people per square mile) was then compared against this ratio using linear regression.

#### Command-Line Output (`Question_1.py`)

```text
---- Linear Regression Results ----

Slope: 0.0012615133535904465
Intercept: 2.9654202465891975

Correlation coefficient: 0.4104009918668455
R-squared: 0.16842897412529056

T-statistic: 2.7375344253559435
P-value (positive slope): 0.004729466109317548

There is a statistically significant positive relationship.
```

#### Statistical Results

- **Positive Slope (0.00126):** The regression produced a positive slope, indicating that the electric-to-hybrid vehicle ratio generally increases as population density increases.
- **Correlation Coefficient (r = 0.4104):** There is a moderate positive correlation between population density and the EV-to-hybrid ratio.
- **R-squared (0.1684):** Population density explains approximately 16.84% of the variation in the EV-to-hybrid ratio. This suggests that other factors also contribute substantially to the distribution of vehicle types.
- **T-statistic (2.7375):** The positive t-statistic provides evidence that the relationship has a positive direction.
- **P-value (0.00473):** The p-value is below the significance level of `α = 0.05`, indicating that the positive relationship is statistically significant.

#### Question 1 Plots

![Population Density vs. EV-to-Hybrid Ratio](Question%20Answers/q1_ev_hybrid_ratio.png)
- **Population Density vs. EV-to-Hybrid Ratio:** A scatter plot comparing population density against the ratio of electric vehicles to hybrid vehicles across all 39 counties. The linear regression line illustrates the overall positive relationship.

![Electric vs. Hybrid Vehicle Counts](Question%20Answers/q1_vehicle_comparison.png)
- **Electric vs. Hybrid Vehicle Counts:** A comparison of total electric and hybrid vehicle registrations across the 10 most densely populated counties, ordered from highest to lowest population density.

### Question 1: Electric Vehicle Type vs. Population Density

- **Higher Population Density Is Associated with a Higher EV-to-Hybrid Ratio:** The linear regression produced a positive slope of `0.00126`, suggesting that electric vehicles become more common relative to hybrid vehicles as population density increases. This supports our original hypothesis that densely populated areas tend to favor electric vehicles over hybrids.

- **The Relationship Is Statistically Significant:** The one-sided t-test produced a t-statistic of `2.7375` and a p-value of `0.00473`. Since the p-value is below our significance level of `α = 0.05`, we reject the null hypothesis and conclude that there is statistically significant evidence of a positive relationship between population density and the EV-to-hybrid ratio.

- **Population Density Is Not the Only Influencing Factor:** Despite the statistically significant relationship, the correlation coefficient of `0.4104` indicates only a moderate correlation. Additionally, the R-squared value of `0.1684` means that population density accounts for approximately 16.84% of the variation in the vehicle ratio. This suggests that other factors, such as income, charging infrastructure, commuting distances, and vehicle availability, may also influence vehicle preferences.

- **Key Takeaway:** Our results support the hypothesis that electric vehicles are more common relative to hybrid vehicles in areas with higher population densities. Conversely, less densely populated counties generally have lower EV-to-hybrid ratios. However, population density alone does not explain most of the variation in vehicle distribution, suggesting that other geographic and socioeconomic factors also influence vehicle adoption.


### Question 2: Model Popularity vs. Rated Electric Range
#### Data Filtering Note
Out of 300,142 total vehicle registrations in `Data/export.csv`, 197,085 records had an `Electric Range` of `0` miles (the Washington State DOL stopped recording EPA range estimates for newer BEV models). Filtering to `Electric Range > 0` yielded **103,022 vehicles** with verified rated electric ranges (`38,726` in the Top 5 models and `64,296` in all other models).
#### Command-Line Output (`Question_2.py`)
```text
----Top 5 Most Popular EV Models----
Top 5 Models: ['MODEL 3', 'LEAF', 'RAV4 PRIME (PHEV)', 'MODEL S', 'BOLT EV']
----Overall Group Statistics----
Top 5 Models: Mean=177.3229613179776, STD=84.3636650762329
Other Models: Mean=61.92282568122434, STD=74.87350444759443
----One-Sided Two Sample T-Test----
Significance Level (Alpha): 0.05
T-Statistic: 221.68760466153347
T-Test P-Value: 0.0
T-Test Decision: Reject Null Hypothesis: Top 5 Models have a significantly higher electric range.
----Chi-Square Test on Electric Range Bins---
Range Bins: ['Short (<50 miles)', 'Medium (50-200 miles)', 'Long (>200 miles)']
Observed (Top 5): [ 4872  9939 23915]
Observed (Other): [48288  8228  7780]
Expected(Top 5): [19982.85958339  6828.9806255  11914.15979111]
Chi-Square Statistic: 24931.197139234486
Chi-Square P-Value: 0.0
Chi-Square Decision: Reject Null Hypothesis: Bin counts for top 5 models differ from expected
```

#### Question 2 Script & Artifacts
- **Python Script:** [`Question Answers/Question_2.py`](Question%20Answers/Question_2.py)
- **Generated Plots:**

![Normalized Distribution of Rated Electric Range](Question%20Answers/q2_range_histogram.png)

![EV Range Bin Distribution: Top 5 Models vs. Other Models](Question%20Answers/q2_range_bins_bar.png)



### Question 3: CAFV Eligibility Distribution Across Counties

#### Data Analysis

For Question 3, vehicle registrations from across **39 Washington State counties** were analyzed to determine whether there is a correlation between the number of CAFV eligible vehicles and population density. Our hypothesis was that people in denser areas would be more likely to buy electric cars with a certification related to environmental friendliness. Secondly, analysis was performed comparing vehicle year to CAFV eligibility to determine if newer or older cars were more likely to be CAFV eligible. Our hypothesis was that newer cars would be designed with environmental impact in mind and as a result would be more likely to be CAFV eligible. 

In order to test our hypotheses, a Chi-2 test was performed comparing CAFV eligibilty to population density, and a two sided independent T-Test was performed using vehicle year and CAFV eligibility status.

Chi Squared:

$$
{\chi^2}=\frac{(\text{Observed - Expected})^2}{\text{Expected}}
$$

T-Test:

$$
\text{t}=\frac{{\bar{x}_1 - \bar{x}_2}}{{S_p}\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}
$$

For the Chi2 test, a P-Value < 0.05 indicated that the distribution of CAFV eligible vehicles was related to the population distribution.
For the T-Test a P-Value < 0.05 indicated that there was a difference in the year of CAFV eligible vehicles vs. non-eligible vehicles.


#### Command-Line Output (`Question_3.py`)

```text
---- Code Results ----

Chi2-Square Test Chi2_stat: 50142.132682781456
Chi-Square Test P-Value: 0.0

Reject the null hypothesis: There is a significant association between CAFV eligibility and population density.

T-Test T-Stat: -338.84987915692346
T-Test P-Value: 0.0

Reject the null hypothesis: There is a significant difference in model years between CAFV eligible and non-eligible cars.

Average eligible year 2019.66 std: 3.68
Average non-eligible year 2023.36 std: 2.13
```

#### Statistical Results

* **Chi Squared P-Value (0):** P-Value less than $\alpha = 0.05$, null hypothesis rejected
* **T-Test P-Value (0):** P-Value less than $\alpha = 0.05$, null hypothesis rejected
* **Average Eligible Year (2019.66):** The average year of eligible cars was 2019.66 with a standard deviation of 3.68
* **Average Non-Eligible Year (2023.36):** The average year of non-eligible cars was 2023.36 with a standard deviation of 2.13


#### Question 3 Plots

![Population Density vs. County](Question%20Answers/pop_dens_by_county.png)
**Population Density vs. County:** A horizontal bar graph showing the population density for each county.

![CAFV Eligibility vs. County](Question%20Answers/CAFV_by_county.png)
**CAFV Eligibility vs. County:** A horizontal bar graph showing the number of CAFV eligible vehicles in each county.


## Conclusions: 


### Question 2: Model Popularity vs. Rated Electric Range
* **Popular EVs Have Much Longer Range:** The top five most popular EV models (`MODEL 3`, `LEAF`, `RAV4 PRIME (PHEV)`, `MODEL S`, and `BOLT EV`) average **177.3 miles** of rated electric range, nearly triple the **61.9-mile** average of all other models. Because the one-sided t-test gave a p-value well below $\alpha = 0.05$ ($t = 221.69, p < 0.0001$), we **reject the null hypothesis** and confirm that top-selling models have significantly higher electric range.
* **Buyers Strongly Prefer Long-Range EVs:** The chi-square test across range categories also gave a p-value well below $\alpha = 0.05$ ($\chi^2 = 24,931.20, p < 0.0001$), so we **reject the null hypothesis** that range and popularity are unrelated. Over **61.8%** of top-five vehicles fall into the **Long Range (>200 miles)** category, whereas **75.1%** of all other vehicles are **Short Range (<50 miles)** plug-in hybrids.
* **Key Takeaway:** Driving range is a major factor behind EV adoption in Washington State. Vehicles offering more than 200 miles per charge make up the majority of the most popular models on the road.

### Question 3: CAFV Eligibility Distribution Across Counties
* **Number of CAFV Vehicles is Connected to Population Density** The Chi squared test gave a P-Value smaller than python can display defaults to displaying 0. This means that the P-Value is significantly smaller than $\alpha = 0.05$, which means that we **reject the null hypothesis** of there being no correlation between the number of CAFV vehicles and population density. This supports our initial hypothesis that there was a correlation between the number of CAFV vehicles and the population density of a county.

* **CAFV Eligibility Status is Strongly Correlated With Vehicle Year** The two sided independent T-Test also gave a P-Value so small that python displayed it as 0. This is much less than $\alpha = 0.05$, so the **null hypothesis is rejected**. This means that there is a very strong statistically significant correlation between a vehicles model year and its CAFV eligibility. 

* **CAFV Eligible Vehicles Are Older** Looking further into the T-Test results reveals that the average year for the eligible vehicles was **2019.66** with a standard deviation of **3.68** while the ineligible vehicles had an average model year of **2023.36** and a standard deviation of **2.13**. While we found that our initial hypothesis was supported by the data, this further analysis shows that our initial reasoning was flawed. In actuality, it is the older vehicles that are more likely to be CAFV eligible, not the newer vehicles. 

* **Key Takeaway:** The key takeaway is that while CAFV eligibility is strongly correlated with population density and model year, that does not show the whole picture. There are many factors impacting these results and they are not all represented in our data. We are lacking an empirical reason for why the older vehicles are more likely to be CEFV eligible and our results from the Chi Squared test do not necessarily allow us to draw conclusions on our initial claim of environmental motivation. More data and research along with our current results would likely allow us to draw much more meaningful conclusions.


## Individual Reflection
### Reflection: Diego Rocabado
#### Process, Surprises, Lessons Learned
While working on the project, I was tasked with solving question 2 of our team’s analysis of the car dataset. Throughout the process, I enjoyed connecting statistical testing with real-world registration data. Before performing the analysis, I was expecting that the popular vehicle models would have a higher average electric range compared to lower popularity models. After performing the t-test and chi-square test, I found that there was statistical evidence that supported my assumption. The top five popular models had an average of about 177.3 miles of electric range compared to around 61.9 miles of electric range for the other models. I also learned that over 61.8% of the vehicles in the top five models fell into the >200 mile bin.

I was surprised by the amount of data cleaning that needed to be applied to the dataset. Out of 300,142 total registrations, 197,085 entries had an electric range of 0 miles due to EPA values not being recorded for newer models. I had to filter each electric range entry and keep the entries that had an electric range bigger than zero. After applying the filter, I was left with 103,022 verified records. After looking at the range bins, I learned that PHEVs and older models were responsible for shaping the <50 mile category outside the top five models. This taught me that creating the statistical question is only half the problem and that understanding how real-world data is collected, recorded, and missing determines what conclusions are valid.

If I were doing this project again, I would discuss with my teammates and standardize the file paths and repository structure at an earlier point within the project. Additionally, I would utilize vectorized pandas filtering instead of applying a loop that goes through each unique model at a time, which would make my code faster and look cleaner.

#### Growth Over the Project and Semester
Reflecting on my growth from the start of the semester, I feel confident coding in Python and utilizing Python packages like pandas, numpy, matplotlib, and scipy.stats. Additionally, I feel confident using Python to move from raw data to hypothesis tests and clear visualizations. I also have learned how to coordinate with team members to use Github branches and keep documentation in sync with code updates. I am very happy with my growth over the semester, along with my growth in skills like coding and statistical analysis. My work habits have improved since the start of the semester. Breaking a larger project into phases helped me pace my work rather than leaving everything to the end. It also helped me not feel overwhelmed when thinking about the workload of the overall project.

#### Feedback on the Assignment and Course Preparation
The phase structure of the project along with the prior lectures and assignments gave me a solid foundation in completing this project. My foundation in hypothesis tests, working with arrays, working with dataframes, and generating plots was vital in my ability to complete this project. Having clear expectations for each phase kept the project organized and manageable along with other coursework. Having a lecture on proper README formatting would make it easier to create a report that meets the expectations of the instructor.

### Reflection: Drew Cutright

#### Learning from Process 
Overall, this group of final assignments helped me move from simply understanding datasets, statistics, and the code that supports them to being able to use these Python tools. I was surprised that the questions we formed are not necessarily helpful or possible to answer in their current form. I really had to learn how to move from understanding a dataset to asking a useful question based on the data types. For instance, I found that comparing the two EV and Hybrid data sets to each other using a T-test did not tell me anything, because the two data sets were not on the same scale. If I could do this again, I would definitely take more time to understand the validity of these statistical analyses. It seems that there are conditions for some statistical analyses, for instance, whether the two sets of data are normalized or not. I would like to check these to gain a better understanding of the statistical packages in Python.

#### Growth and Course Evaluation 
I came into this course with an understanding of coding and numeric algorithms from a previous math class. We used MATLAB in that course, so it was nice to transition to a different coding language. I definitely obtained a more robust understanding of statistics and how to implement statistical tools in a data set. It was especially helpful to learn and use Python because of its prevalence in other fields and job applications. I have already used it to simulate and optimize a trebuchet concept. My study and work habits have changed in that I complete large projects much before they are due. I am glad that this project was sectioned into four major parts, as that was helpful in establishing benchmarks throughout the semester. As for constructive feedback, I would suggest avoiding running the code step by step in the debugger during lecture, as it is hard to read and follow. It would be easier if the professor explained it with pictures and the commands, inputs, and outputs in a text box. 

### Reflection: Kieran Tennyson

#### Process and Learning
For my part of the project I worked on Question 3 where I analyzed the vehicles with CEFV eligibility. In my initial approach to the question, I knew I would need to extract very specific parts of the entire dataset in order to perform the statistical tests. After doing so and starting on the function for the Chi2 test, I realized that I had not been nearly as careful as I needed to be when extracting and cleaning the data. This required me to research and learn new techniques for how to clean and sort data. Going back to the Chi2 test, I spent a very long time trying to get it to work. I do not have a background in statistics, so I spent many hours trying to find the right information for the Chi2 test, and many more trying to verify that I had done it correctly. Luckily, the T-Test went much smoother, it was simple to find the sets I was comparing, and determining what type of T-Test to use did not take too much research. 

I feel as though I learned a lot about the importance and methodology of cleaning data, while the vehicle registration dataset looked well put together at a glance, there was a lot of missing, incorrect, or irrelevant data included. I had to discover then deal with the fact that the dataset included many entries from outside Washington despite it being only for washington. I also had to account for NaN values or incorrect datatypes. This is something that I knew about, but had never seen on this scale before. I also advanced my knowledge of statistics through this project. I knew very little about T-Tests and Chi2 tests before this and in order to make sure they worked properly, I had to gain a much better understanding of what was happening inside the function.

If I were to do this project again I would definitely spend a lot more time ensuring that the data I needed was properly cleaned and outputting exactly what I needed before I moved on to the statistical tests. Doing so would help me to avoid a lot of wasted time and confusion trying to get a function to work with the wrong type of data. I would also do more initial research into the types of statistical tests available. I believe I was able to get the Chi2 test to work properly in the end, but in hindsight, I believe there is likely a different type of test that would better suit my data and give more meaningful results.

#### Course Growth
Before taking this course I had already taken coding classes in the past as well as having experience with MATLAB and Arduino in my engineering courses. I thought I had a pretty decent understanding of the basics of Python, and at first it seemed that way. However, as we got deeper into the course I began encountering a deeper level of programming than I was familiar with and I believe that after completing assignments and projects I am now writing code at a much higher level than before. Dataframes were entirely new to me and I think they are a much more efficient way of sorting datasets than I had encountered previously. I also learned a lot about statistics, I still do not feel very knowledgeable, but I now understand how to implement multiple types of statistical tests as well has how to interpret their results.

#### Feedback on Assignment and Course
For this course my main feedback is that I would have liked more information and teaching on the statistics we were using. I have not had any experience with statistics in school before, so the coverage of the statistical tests felt very light and incomplete to me. This hindered me when I was trying to write code because I did not understand the specifics of the data I needed to be using for said tests. It also would have been helpful to have some sort of information about other options for tests that could be used on the final project, since what we learned in class wasn't always applicable to all types of analysis. Finally, I would have liked for the readme formatting to be covered at least briefly during class.

## References

[1] “State of Washington - Electric Vehicle Population Data,” Data.gov, 2026. https://catalog.data.gov/dataset/electric-vehicle-population-data?from_hint=eyJzb3J0IjoicG9wdWxhcml0eSJ9 (accessed Oct. 29, 2026).  
[2] “WAOFM - Census - Population Density by County by Decade, 1900 To 2020,” Data.gov, July 06, 2023. http://catalog.data.gov/dataset/waofm-census-population-density-by-county-by-decade-1900-to-2020 (accessed Oct. 29, 2026).
