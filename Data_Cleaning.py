import pandas as pd

df = pd.read_csv(r'D:\INTERNSHIP (DATA ANALYSTIC)\Future Interns\TASK 3\Nov-2019.csv')

# Convert types

df['event_time'] = pd.to_datetime(df['event_time'])
df['event_type'] = df['event_type'].astype(str)
df['product_id'] = pd.to_numeric(df['product_id'], errors='coerce')
df['price'] = pd.to_numeric(df['price'], errors='coerce')
df['user_id'] = pd.to_numeric(df['user_id'], errors='coerce')

# Drop important missing values only
# subset=['event_time', 'event_type', 'product_id', 'price']
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

# Keep valid events
df = df[df['event_type'].isin(['view', 'cart', 'purchase'])]

# Remove invalid price
df = df[df['price'] > 0]

# Feature engineering
df['date'] = df['event_time'].dt.date
df['month'] = df['event_time'].dt.month
df['hour'] = df['event_time'].dt.hour

df.to_csv('Clean_Nov_2019.csv', index=False)
