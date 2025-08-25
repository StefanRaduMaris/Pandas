

import pandas as pd

#citire fisier
df = pd.read_csv("Rezultat.csv")
#transformam in string
print(df.to_string())
#Afisam numarul de linii si coloane
print(df.shape)

df=pd.read_csv('songs.csv')
print(df.to_string())
print(df.shape)

#iteram prin date si afisam genre
for index,row in df.iterrows():
     print(row['genre'])

#scrierea intr-un csv folosind pandas
df = pd.DataFrame(data=[['One','U2','1991','Rock','276']],columns=['track','artist','released','genre','length(seconds'])
df.to_csv('song.csv',index=False)

#afisare folosind iloc(ne afiseaza randul header + echipele din linia respectiva)
df = pd.read_csv('Rezultat.csv')
print(df.iloc[0].to_string())

#afisarea mai multor linii
df = pd.read_csv('Rezultat.csv')
print(df.iloc[0:4].to_string())

#afisarea elementului pe pozitia din parantezele iloc
print(df.iloc[1,2])

#id pentru coloane(nu merge pentru ca nu am niste numere la inceput pt a prelua acele date)
#df = pd.read_csv('Rezultat.csv',index_col="Grupa")

# #afisarea intersectie coloana 2 si echipa 2
#print(df.loc[2,"Echipa2"])

df = pd.read_excel('DMSP4_08_01-users_rentals.xlsx')
print(df)

# Cum arată datele celui de-al 10-lea utilizator al bibliotecii?
# Care este numele de familie al celui de-al 56-lea membru al bibliotecii?
# Care este numărul de telefon al primului membru al bibliotecii?
# Care sunt numerele de telefon ale tuturor utilizatorilor bibliotecii?


tenth_user = df.iloc[9]
last_name = df.loc[55,'lastname']
phone_number = df.loc[0,'phone']

print(f'''Utilizatorul 10 : {tenth_user} \n # Care este numele de familie al celui de-al 56-lea membru al bibliotecii? : {last_name} \n
     Care este numărul de telefon al primului membru al bibliotecii? {phone_number} 
''')

for index,row in df.iterrows():
    print(row['phone'])

#Metoda 2 afisare telefoane

all_phone = df['phone']
print(all_phone)

songs = pd.read_csv("songs.csv")

songs.to_excel("songs.xlsx")

df = pd.read_excel('DMSP4_08_01-users_rentals.xlsx')
print(df.dtypes)

#schimbarea typului in int in dataframe
#avem erori in excel puse intentionat pt a nu merge 
# df["total_rentals"] = df['total_rentals'].astype('int')
# print(df.dtypes)

#solutia este aceasta folosirea to_numeric
df["total_rentals"] = pd.to_numeric(df["total_rentals"],errors="coerce")
print(df.dtypes)

df["id"] = df['id'].astype('int16')
print(df.dtypes)

month = df.loc[1,'rental_date'].month
print(month)

#luam data de azi
today = pd.Timestamp.today() 
#luam data din tabel cand a fost imprumutata cartea 
diff = today-df.loc[1,'rental_date']
#afisare daca s-au depasit 31 de zile 1
print(diff.days>31)
#varianta 2 de afisare 

print(diff>pd.Timedelta(days=31))


 