"""
This program  reads the csv file health_data.csv using Pandas 
and plot the data using matplotlib. also it create scatter plots for, 
weight vs height,age vs weight,height vs age,gender vs height ,gender vs weight 
"""
import pandas as pd 
import matplotlib.pyplot as plt 
 
#reading the csv file 
df = pd.read_csv(r"C:\Users\userr\OneDrive\Desktop\fods4\health_data.csv")

print("Dataset loaded successfully! ")
print(f"Total records: {len(df)}")
print("\nFirst 5 rows of the data: ")
print(df.head())

#creating a figure with multiple subplots
fig, axes = plt.subplots(3, 2, figsize=(14,12))
fig.suptitle("Health Data Scatter Plots", fontsize=16)

#1. Weight vs Height 
axes[0, 0].scatter(df['weight'], df['height'], color='blue' , alpha=0.6)
axes[0, 0].set_title("Weight vs Height")
axes[0, 0].set_xlabel("Weight")
axes[0, 0].set_ylabel("Height")
axes[0, 0].grid(True)

#2. Age vs Weight 
axes[0, 1].scatter(df['age'], df['weight'], color='green', alpha=0.6)
axes[0, 1].set_title("Age vs Weight")
axes[0, 1].set_xlabel("Age")
axes[0, 1].set_ylabel("Weight")
axes[0, 1].grid(True)

#3. Height vs Age 
axes[1, 0].scatter(df['height'], df['age'], color='red', alpha=0.6)
axes[1, 0].set_title("Height vs Age")
axes[1, 0].set_xlabel("Height")
axes[1, 0].set_ylabel("Age")
axes[1, 0].grid(True)

#4. Gender vs Height using different color for male / female
if df['gender'].dtype == 'object': 
    genders = df['gender'].unique()
    colors = {'Male': 'blue', 'Female': 'pink'}
    for g, color in zip(genders, colors): 
        subset = df[df['gender'] == g]
        axes[1,1]. scatter(subset['gender'], subset['height'],
                           label=g, color=color, alpha=0.7)
else:
    #if gender is numeric like 0/1 
    axes[1, 1].scatter(df['gender'], df['height'], color='purple', alpha=0.6)

axes[1, 1].set_title("Gender vs Height")
axes[1, 1].set_xlabel("Gender")
axes[1, 1].set_ylabel("Height")
axes[1, 1].grid(True)
if 'genders' in locals():
    axes[1, 1].legend()

#5. Gender vs Weight 
if df['gender'].dtype == 'object':
    for g, color in zip(genders, colors):
        subset = df[df['gender'] == g]
        axes[2, 0].scatter(subset['gender'], subset['weight'],
                           label=g, color=color, alpha=0.7)
else: 
    axes[2, 0].scatter(df['gender'], df['weight'], color='orange', alpha=0.6)

axes[2, 0].set_title("Gender vs Weight")
axes[2, 0].set_xlabel("Gender")
axes[2, 0].set_ylabel("Weight")
axes[2, 0].grid(True)
if 'genders' in locals():
    axes[2, 0].legend()

#hiding the unused subplot at bottom right 
axes[2, 1].axis('off')

plt.tight_layout(rect=[0, 0, 1, 0.96], h_pad=3.0) #adjusting for suptitle 
plt.show()

print("\nAll scatter plots have been generated and displayed. ")
