

import pandas as pd

#extract data
df = pd.read_excel('DMSP4_08_01-users_rentals.xlsx')
#filter data
mask = (pd.Timestamp.today() - df['rental_date']) > pd.Timedelta(days=31)
new_df = df[mask]
print(new_df)
#sorting_data
new_df2 = new_df.sort_values(by='rental_date', ascending=True)

df['overdue_time'] =  (pd.Timestamp.today() - new_df2['rental_date']).dt.days - 31
print(df['overdue_time'])


#Operatii cu Series

data_a = pd.Series([10, 20, 30, 40, 50], name="values")
data_b = pd.Series([5, 4, 3, 2, 1], name="values")

result = data_a * data_b
print(result)

#elimina coloane
new_df2.drop(['address', 'gender', 'city', 'active'], axis=1, inplace=True)
new_df2.to_excel("overdue_users.xlsx", index=False)
