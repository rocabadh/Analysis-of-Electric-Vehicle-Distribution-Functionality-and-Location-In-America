################################################################################################################################
# Question 1
# ENGR 315
# Drew Cutright
# 
# Description:
#
# Question 1 states:
#
#   "Is there a relationship between the number of Battery Electric Vehicles and 
#   Plug-in Hybrid Electric Vehicles compared to population density?"
#
# We suspect that plug in hybrids will be more common in areas with lower population density, and 
# electric vehicles will be more common in areas with higher population density.
#
################################################################################################################################

# Import packages
import scipy as sp
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

# Import population data and vehicle data

vehicle_data_source = '../data/car_data.csv'
population_data_source = '../data/pop_dens_county.csv'

# Create data frames for both data sets
vehicle_data_frame = pd.read_csv(vehicle_data_source)
population_data_frame = pd.read_csv(population_data_source)

### Find population desity per region

# Pull out density population data
population_density_2026 = population_data_frame[['County Name', 'Population Density 2026']].copy()

# Make sure population density is in numeric form and not text
# The replace function removes commas so that the value does not register as text.
population_density_2026['Population Density 2026'] = pd.to_numeric(
    population_density_2026['Population Density 2026'].astype(str).str.replace(',', '', regex=False),
    errors='coerce'
)

# Get Rid of Washington State Data
population_density_2026 = population_density_2026.drop(0)

# Order region from largest to smallest wrt population density
population_density_2026.sort_values(by=['Population Density 2026'], ascending=False, inplace=True, ignore_index=True)

### Bin electric vehicles per region

# Consolidate electric vehicles
condensed_vehicle_data_frame = vehicle_data_frame[['County', 'Electric Vehicle Type']]

# Define data fame that will count bins by copying the orriginal data frame.
binned_data = population_density_2026.copy()

# Add two more colums of zeros. This just prepares the data frame for the count function.
binned_data[['Electric Vehicles', 'Hybrid Vehicles']] = 0

# Count Battery Electric Vehicles per county
# We could use a for loop to do this, but by using the data frame funcitons, we
# can quickly calculate the counts. I found that the orriginal loop took too long to compute.
bev_counts = condensed_vehicle_data_frame[
    condensed_vehicle_data_frame['Electric Vehicle Type'] ==
    'Battery Electric Vehicle (BEV)'
]['County'].value_counts()

# Count Plug-in Hybrid Vehicles per county
phev_counts = condensed_vehicle_data_frame[
    condensed_vehicle_data_frame['Electric Vehicle Type'] ==
    'Plug-in Hybrid Electric Vehicle (PHEV)'
]['County'].value_counts()

# Add vehicle counts to their respective counties
binned_data['Electric Vehicles'] = (
    binned_data['County Name'].map(bev_counts).fillna(0) # The .fillna fills any NAN with zero
    # in case there are any problems in the csv file.
)

binned_data['Hybrid Vehicles'] = (
    binned_data['County Name'].map(phev_counts).fillna(0)
)

print('\n')
print(binned_data)

### Graph the results from the binned data

# Select the first 10 bins
x = binned_data['County Name'].iloc[:10]
y1 = binned_data['Electric Vehicles'].iloc[:10]
y2 = binned_data['Hybrid Vehicles'].iloc[:10]

# Create graph
plt.figure(figsize=(12, 6))

plt.plot(x, y1, marker='o', label='Electric Vehicles')
plt.plot(x, y2, marker='s', label='Hybrid Vehicles')

plt.xlabel('County (in order of decreasing population density)')
plt.ylabel('Number of Vehicles')
plt.title('Vehicle Count to Population Density')
plt.xticks(rotation=45, ha='right')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()



### Linear Regression and T-Test

from scipy import stats

# Calculate the ratio of Electric Vehicles to Hybrid Vehicles
binned_data['EV to Hybrid Ratio'] = (
    binned_data['Electric Vehicles'] / binned_data['Hybrid Vehicles']
)

# Remove counties with missing or invalid data
regression_data = binned_data.replace(
    [np.inf, -np.inf], np.nan
).dropna(
    subset=['Population Density 2026', 'EV to Hybrid Ratio']
)

# Define independent and dependent variables
x = regression_data['Population Density 2026']
y = regression_data['EV to Hybrid Ratio']

# Perform linear regression
regression_results = stats.linregress(x, y)

# Extract regression results
slope = regression_results.slope
intercept = regression_results.intercept
r_value = regression_results.rvalue
p_value = regression_results.pvalue
standard_error = regression_results.stderr

# Calculate t-statistic
t_statistic = slope / standard_error

# Calculate one-sided p-value for a positive slope
if slope > 0:
    one_sided_p = p_value / 2
else:
    one_sided_p = 1 - (p_value / 2)

# Print results
print('\n--- Linear Regression Results ---')

print('Slope:', slope)
print('Intercept:', intercept)
print('Correlation coefficient:', r_value)
print('R-squared:', r_value**2)
print('T-statistic:', t_statistic)
print('P-value (positive slope):', one_sided_p)

# Determine statistical significance
alpha = 0.05

if one_sided_p < alpha and slope > 0:
    print('\nThere is a statistically significant positive relationship.')
elif one_sided_p < alpha and slope < 0:
    print('\nThere is a statistically significant negative relationship.')
else:
    print('\nThere is insufficient evidence of a positive relationship.')

### Graph Regression Results

# Generate regression line
x_line = np.linspace(x.min(), x.max(), 100)
y_line = slope * x_line + intercept

plt.figure(figsize=(12, 6))

plt.scatter(x, y, label='County Data')
plt.plot(x_line, y_line, color='red', label='Linear Regression')

plt.xlabel('Population Density (people per square mile)')
plt.ylabel('Electric / Hybrid Ratio')
plt.title('Relationship Between Population Density and EV Type Ratio')

plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
