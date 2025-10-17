import requests
import pandas
import seaborn as sns
import matplotlib.pyplot as plt

# Exercitiu crypto
url1='https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd'
raspuns=requests.get(url1) #fac cerere de date
print(raspuns.text) #afisez textul
if raspuns.status_code == 200: #verific daca cererea a avut succes
    print('Cerere reusita!')
else:
    print('Esuat!')

# Extragerea pretului 
data=raspuns.json() #transform json intr un dictionar
print('Pretul BTC este:',data['bitcoin'])
print('Pretul ETH este:', data['ethereum'])


tabel={'Moneda': ['Bitcoin', 'Ethereum'], #creez un dictionar cu preturile monedelor
       'Pretul (usd)':[data['bitcoin']['usd'], data['ethereum']['usd']]
       }
afisez=pandas.DataFrame(tabel) # creez un tabel folosind un dctionar
afisez['Pret (euro)'] = afisez['Pretul (usd)']*0.93 # adaug o coloana in dictionar ccu pretul in euro
print(afisez)
print(afisez['Pretul (usd)'].max()) 
print(afisez['Pretul (usd)'].min())
print(afisez['Pretul (usd)'].mean())

# Grafic
sns.set_style('dark')
sns.barplot(x='Moneda', y='Pretul (usd)', data=afisez, palette='coolwarm')
plt.title('Crypto', fontsize=12)
plt.xlabel('Moneda')
plt.ylabel('Pret in USD')
plt.show()