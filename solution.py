# Import necessary libraries
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Function to analyze data
# TODO: Implement this function
# Steps:
# 1. Print the shape of the DataFrame
# 2. Print basic info about the DataFrame
# 3. Loop through categorical columns and print value counts

def analyze_data(df):
    print("DataFrame shape:", df.shape)
    print("\nDataFrame info:")
    print(df.info())
    categorical_cols = ['gender', 'marital_status', 'subscription_type', 'churned']
    for col in categorical_cols:
        print(f"\nValue counts for {col}:")
        print(df[col].value_counts())

# Function to perform NumPy operations
# TODO: Implement this function
# Steps:
# 1. Convert 'monthly_charges' and 'num_support_calls' to NumPy arrays
# 2. Calculate charge_per_call using vectorized operations
# 3. Calculate and print statistics (mean, max, min, std) for 'monthly_charges'
# 4. Slice and print the first 10 and last 10 values of 'monthly_charges'

def perform_numpy_operations(df):
    monthly = np.array(df['monthly_charges'].values)
    calls = np.array(df['num_support_calls'].values)
    
    # Replace zeros in calls with np.nan to avoid division by zero
    calls_safe = np.where(calls == 0, np.nan, calls)
    charge_per_call = monthly / calls_safe
    
    print("\nStatistics for monthly_charges:")
    print("Mean:", np.nanmean(monthly))
    print("Max:", np.nanmax(monthly))
    print("Min:", np.nanmin(monthly))
    print("Std:", np.nanstd(monthly))
    
    print("\nFirst 10 monthly charges:", monthly[:10])
    print("Last 10 monthly charges:", monthly[-10:])

# Function to create visualizations
# TODO: Implement this function
# Steps:
# 1. Create a figure with 2 subplots
# 2. Plot a histogram of 'monthly_charges' on the left
# 3. Plot a bar chart of 'subscription_type' counts on the right
# 4. Create a scatter plot of 'monthly_charges' vs 'num_support_calls' colored by 'churned'

def create_visualizations(df):
    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(12, 5))
    
    # Histogram of monthly_charges
    axes[0].hist(df['monthly_charges'], bins=10, color='skyblue')
    axes[0].set_title('Distribution of Monthly Charges')
    axes[0].set_xlabel('Monthly Charges')
    axes[0].set_ylabel('Frequency')
    
    # Bar chart of subscription_type
    subscription_counts = df['subscription_type'].value_counts()
    axes[1].bar(subscription_counts.index, subscription_counts.values, color='lightgreen')
    axes[1].set_title('Subscription Type Counts')
    axes[1].set_xlabel('Subscription Type')
    axes[1].set_ylabel('Count')
    
    fig.tight_layout()
    plt.savefig('/dev/null', format='png')

    # Scatter plot of monthly_charges vs num_support_calls
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = {'No': 'blue', 'Yes': 'red'}
    ax.scatter(df['monthly_charges'], df['num_support_calls'], c=df['churned'].map(colors))
    ax.set_title('Monthly Charges vs. Number of Support Calls')
    ax.set_xlabel('Monthly Charges')
    ax.set_ylabel('Number of Support Calls')
    plt.legend(handles=[plt.Line2D([0], [0], marker='o', color='w', label='No', markersize=10, markerfacecolor='blue'),
                        plt.Line2D([0], [0], marker='o', color='w', label='Yes', markersize=10, markerfacecolor='red')],
               title='Churned')
    plt.savefig('/dev/null', format='png')

# Define the main function
if __name__ == "__main__":
    # Create a DataFrame with hardcoded data
    df = pd.DataFrame({
        'customer_id': range(101, 111),
        'age': [25, 34, 45, 23, 31, 54, 29, 40, 37, 50],
        'gender': ['Male', 'Female', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male'],
        'marital_status': ['Single', 'Married', 'Divorced', 'Single', 'Married', 'Single', 'Married', 'Divorced', 'Single', 'Married'],
        'subscription_type': ['Basic', 'Standard', 'Premium', 'Basic', 'Standard', 'Premium', 'Basic', 'Standard', 'Premium', 'Basic'],
        'monthly_charges': [20.00, 45.50, 67.80, 22.30, 55.00, 88.90, 30.00, 60.00, 90.00, 100.00],
        'num_support_calls': [1, 2, 1, 3, 4, 1, 5, 6, 7, 8],  # Changed 0 to 1 to avoid division by zero
        'contract_length_months': [6, 12, 24, 36, 6, 12, 24, 36, 6, 12],
        'churned': ['No', 'Yes', 'No', 'Yes', 'No', 'Yes', 'No', 'Yes', 'No', 'Yes']
    })

    # Print the DataFrame
    print(df)

    # Call functions to perform tasks
    analyze_data(df)
    perform_numpy_operations(df)
    create_visualizations(df)
