import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('D:\INTERNSHIP (DATA ANALYSTIC)\Future Interns\TASK 3\Clean_Nov_2019.csv')
# print(df.head())

# ===============================================================
# Step 1: Count each stage
# ===============================================================

funnel_calculation=df['event_type'].value_counts()

views=funnel_calculation.get('view',0)
carts=funnel_calculation.get('cart',0)
purchases=funnel_calculation.get('purchase',0)
print("Views:", views)
print("Cart:", carts)
print("Purchase:", purchases)
print('\n')

# ==================================================================
# Step 2: Conversion Rates
# ==================================================================

view_to_cart=(carts/views)*100
cart_to_purchase=(purchases/carts)*100
overall_conversion = (purchases / views) * 100
print("View → Cart Conversion: ", view_to_cart)
print("Cart → Purchase Conversion: ", cart_to_purchase)
print("Overall Conversion: ",overall_conversion)
print('\n')

# ====================================================================
# Step 3: Drop-off Analysis 
# ====================================================================
drop_view_cart=100-view_to_cart
drop_cart_purchase=100-cart_to_purchase

print("Drop from View → Cart:", drop_view_cart)
print("Drop from Cart → Purchase:", drop_cart_purchase)
print('\n')

# ====================================================================
# Step 4: Analysis by Category 
# ====================================================================
category_analysis=df.groupby(['category_code','event_type']).size().unstack(fill_value=0)
print(category_analysis.head())

# ====================================================================
# Step 5: Funnel Visualization
# ====================================================================

stages = ['View', 'Cart', 'Purchase']
values = [views, carts, purchases]

plt.figure()
plt.plot(stages, values, marker='o')
plt.title("Funnel Analysis")
plt.xlabel("Stages")
plt.ylabel("Users")
plt.show()