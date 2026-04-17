"""
This program reads the data from the file health_data.csv into Pandas DataFrame. 
It add two new columns BMI and Health_Status, Also calculates BMI for each record
BMI = Weight/Height , health_status is based on BMI values where BMI < 18.5 : Underweight
18.5 ≤ BMI ≤ 24.9 : Healthy range, 25 ≤ BMI ≤ 29.9 : Overweight risk, 
30 ≤ BMI ≤ 34.9 : High risk of diabetes/heart disease, BMI ≥ 40 : Critical health condition
"""
import pandas as pd 

#reading the csv file 
df = pd.read_csv("health_data.csv")

print("Original dataset loaded successfully! ")
print(f"Total records: {len(df)}")
print("\nFirst 5 rows before processing: ")
print(df.head())

#height should be in meters and weight in kg 
#if csv has height in cm, df['height] = df['height]/100
df['height_m'] = df['height'] / 100.0

#calculate BMI = Weight / (Height ** 2)
df['BMI'] = df['weight'] / (df['height_m'] ** 2)

#Round BMI to 2 decimal places for readability 
df['BMI'] = df['BMI'].round(2)


#Function to determine Health Status based on BMI 
def get_health_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi <= 24.9:
        return "Healthy range"
    elif 25 <= bmi <= 29.9:
        return "Overweight risk"
    elif 30 <= bmi <= 34.9:
        return "High risk of diabetes/heart disease"
    else:                                            # BMI >= 40
        return "Critical health condition"
    

# Apply the function to create Health_status column 
df['Health_Status'] = df['BMI'].apply(get_health_status)

#Final columns in desired order 
final_columns = ['age' , 'height', 'weight' , 'gender' , 'BMI' , 'Health_Status']
df = df[final_columns]

print("\n" + "="*70)
print("PROCESSED DATA WITH BMI & HEALTH STATUS")
print("="*70)
print(df.head(15)) # to show more rows 

print("\n" + "="*50)
print("SUMMARY")
print("="*50)
print(f"Average BMI: {df['BMI'].mean():.2f}")
print("\n Health Status Distributions : ")
print(df['Health_Status'].value_counts())


#saving the updated dataframe to a new CSV 
df.to_csv("health_data_with_bmi_csv", index=False)
print("\nUpdated data saved to 'health_data_with_bmi.csv'")