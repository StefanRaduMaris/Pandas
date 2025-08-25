

#varianta 1 in care citim fisierul, facem o lista goala,obtinem data de azi,verificam fisierul , adaugam in lista
import pandas as pd
df = pd.read_excel('DMSP4_08_01-users_rentals.xlsx')
rows = []
today = pd.Timestamp.today()
for index, row in df.iterrows():
    interval = today - row['rental_date']
    if(interval > pd.Timedelta(days=31)):
        rows.append(row)

new_df = pd.DataFrame(data=rows, columns=df.columns)
print(new_df)

#varianta 2 folosind masca

#extract data
df = pd.read_excel('DMSP4_08_01-users_rentals.xlsx')
#filter data
mask = (pd.Timestamp.today() - df['rental_date']) > pd.Timedelta(days=31)
new_df = df[mask]
print(new_df)

mask2 = df['gender'] == 'female'
new_df_2=df[mask2]
print(new_df_2)

#sortare ca persoanele cu cea mai mica intarziere sa apara primii
new_df2 = new_df.sort_values(by='rental_date', ascending=False)
print(new_df2)