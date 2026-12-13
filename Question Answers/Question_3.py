#Importing necessary packages
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from scipy.stats import chisquare, ttest_ind, chi2_contingency



def clean_data(pop_df, car_df):

    #Clean and get the needed data from pop_def

    pop_df = pop_df.drop(0)     #drop the first row which is the data for the entire state

    pop_dens_df=pop_df[['County Name', 'Population Density 2026']]      #take out the relevant columns

    pop_dens_df['Population Density 2026'] = pop_dens_df['Population Density 2026'].str.replace(',', '').str.strip()    #remove commas and extra spaces from population density numbers

    pop_dens_df['Population Density 2026'] = pd.to_numeric(pop_dens_df['Population Density 2026'], errors='coerce')     #convert population density to numbers
    
    pop_dens_df = pop_dens_df.reset_index(drop=True) #makes it so the df starts at 0 not 1


    #clean and get the needed data from car_df

    car_df = car_df[car_df["State"] == "WA"]    #get rid of any data from other states

    car_elig_df=car_df[['County', 'Clean Alternative Fuel Vehicle (CAFV) Eligibility', 'Model Year']] #take out the relevant columns

    car_elig_df["County"] = car_elig_df["County"].astype(str).str.strip()   #clean up the text in the county column


    #get the data for the t-test by creating dfs with the model years of the CAFV eligible and non-eligible cars
    cafv_eligible = car_elig_df[car_elig_df['Clean Alternative Fuel Vehicle (CAFV) Eligibility'] == 'Clean Alternative Fuel Vehicle Eligible']
    cafv_not_eligible = car_elig_df[car_elig_df['Clean Alternative Fuel Vehicle (CAFV) Eligibility'] != 'Clean Alternative Fuel Vehicle Eligible']


    return pop_dens_df, car_elig_df, cafv_eligible, cafv_not_eligible



def CAFV_count(car_elig_df):

    elig_value = "Clean Alternative Fuel Vehicle Eligible"

    #Check for cars that are CAFV eligible, group them by county, count the size of those groupings, 
    # and rename the column to CAFV_Count to make a new dataframe with the county and the count of CAFV eligible cars in that county.
    cafv_per_county = car_elig_df[car_elig_df['Clean Alternative Fuel Vehicle (CAFV) Eligibility'] == elig_value].groupby('County').size().reset_index(name="CAFV_Count")

    #get total number of cars per county, only used if chi2 test type is changed to contingency table type
    car_tot_df = car_elig_df.copy()
    car_per_county = car_tot_df.groupby('County').size().reset_index(name="Total_cars")


    return cafv_per_county, car_per_county


def chi2_test(cafv_per_county, pop_dens_df):



    #merge the two dataframes on the county name so that we can compare the CAFV counts to the population density of each county
    merged = pd.merge(cafv_per_county, pop_dens_df, left_on='County', right_on='County Name', how='inner').drop(columns=['County Name'])


    total_cafv = merged['CAFV_Count'].sum()     #get the total of cars with CAFV eligibility in Washington
    total_pop_dens = merged['Population Density 2026'].sum()    #get the sum of the population densities so that we can calculate the expected number of CAFV eligible cars in each county based on the population density of that county


    #calculate the expected number of CAFV eligible cars in each county based on the population density of that county
    #merged["Expected_CAFV"] = total_cafv * (merged["Population Density 2026"] / total_pop_dens) 
    observed = merged['CAFV_Count']
    #expected = merged['Expected_CAFV']


    #population density scaled to match cafv counts
    expected = (merged['Population Density 2026'] / (77361/984275))     #scale the population density to match the total number of CAFV eligible cars in Washington


    chi2_stat, chi_p_value = chisquare(observed, f_exp=expected)        #calculate the chi2



    return chi2_stat, chi_p_value, merged



def t_test(cafv_eligible, cafv_not_eligible):

    #check the variances of the two groups to determine which type of t-test to use
    elig_var = np.var(cafv_eligible['Model Year'])
    nonelig_var = np.var(cafv_not_eligible['Model Year'])

    if elig_var/nonelig_var > 4 or nonelig_var/elig_var > 4:    #determine which type of variance
        var_equal = False
    else:
        var_equal = True

    #t-test to compare the means of the two groups
    t_stat, p_value = ttest_ind(cafv_eligible['Model Year'], cafv_not_eligible['Model Year'], equal_var=var_equal)  


    return t_stat, p_value


def pop_dens_plot(pop_dens_df):     #plot horizontal bar chart of population density by county


    pop_sorted = pop_dens_df.sort_values('Population Density 2026', ascending=False).head(15).iloc[::-1]  #sort the dataframe by population density to make the bar chart easier to read

    plt.figure(figsize=(10, 6))
    bars = plt.barh(pop_sorted["County Name"], pop_sorted["Population Density 2026"], edgecolor="black")
    plt.bar_label(bars, padding=4)
    plt.xlabel("Population Density 2026")
    plt.ylabel("County")
    plt.title("Population Density by County (2026)")
    plt.tight_layout()
    plt.show()


    return None


def CAFV_plot(cafv_per_county):     #plot horizontal bar chart of CAFV counts by county   #add the number at the top of the bars?

    cafv_sorted = cafv_per_county.sort_values('CAFV_Count', ascending=False).head(15).iloc[::-1]  #sort the dataframe by CAFV count to make the bar chart easier to read

    plt.figure(figsize=(10, 6))
    bars = plt.barh(cafv_sorted["County"], cafv_sorted["CAFV_Count"], edgecolor="black")
    plt.bar_label(bars, padding=4)
    plt.xlabel("CAFV Count")
    plt.ylabel("County")
    plt.title("CAFV Eligibility by County")
    plt.tight_layout()
    plt.show()


    return None



def main():

    #Relative file path
    path1="../data/car_data.csv"
    path2="../data/pop_dens_county.csv"

    #Load datasets into dataframes
    car_df=pd.read_csv(path1)
    pop_df=pd.read_csv(path2)


    pop_dens_df, car_elig_df, cafv_eligible, cafv_not_eligible = clean_data(pop_df, car_df)

    cafv_per_county, car_per_county = CAFV_count(car_elig_df)

    a = 0.05


    chi2_stat, chi_p_value, merged = chi2_test(cafv_per_county, pop_dens_df)
    print(f"Chi2-Square Test Chi2_stat: {chi2_stat}")
    print(f"Chi-Square Test P-Value: {chi_p_value}")

    if chi_p_value < a:
        print("Reject the null hypothesis: There is a significant association between CAFV eligibility and population density.\n")
    else:
        print("Fail to reject the null hypothesis: There is no significant association between CAFV eligibility and population density.\n")


    t_stat, t_p_value = t_test(cafv_eligible, cafv_not_eligible)
    print(f"T-Test T-Stat: {t_stat}")
    print(f"T-Test P-Value: {t_p_value}")

    if t_p_value < a:
        print("Reject the null hypothesis: There is a significant difference in model years between CAFV eligible and non-eligible cars.\n")
    else:
        print("Fail to reject the null hypothesis: There is no significant difference in model years between CAFV eligible and non-eligible cars.\n")


    #for debugging
    #print(pop_dens_df)
    #print(cafv_per_county)
    #print(merged)
    #print("car per county len",len(car_per_county))


    #visual confirmation of t-test results
    print(f"Average eligible year {cafv_eligible['Model Year'].mean():.2f} std: {cafv_eligible['Model Year'].std():.2f}")
    print(f"Average non-eligible year {cafv_not_eligible['Model Year'].mean():.2f} std: {cafv_not_eligible['Model Year'].std():.2f}")
    #since the not eligible group has a newer average model year, and the variance of the eligible group is much larger,
    # it seems that older cars are more likely to be CAFV eligible because the coniditons for CAFV eligibility require time to meet. 



    pop_dens_plot(pop_dens_df)
    CAFV_plot(cafv_per_county)







main()
