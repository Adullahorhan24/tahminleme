import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Veri oluşturma
data = {
    'Ay': ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'],
    'Toplam Satış Adedi': [1030, 1090, 1160, 1210, 1250, 1300, 1340, 1380, 1400, 1450, 1500, 1600],
    'Ortalama Birim Fiyat': [46]*12,
}

df = pd.DataFrame(data)

# 2️⃣ Ciro hesaplamaları
df['Toplam Ciro'] = df['Toplam Satış Adedi'] * df['Ortalama Birim Fiyat']
df['Net Ciro'] = df['Toplam Ciro'] * 0.85   # %85 net ciro varsayımı
df['Brüt Ciro'] = df['Toplam Ciro'] * 1.10  # %110 brüt ciro varsayımı

# 3️⃣ Basit istatistikler
print("Aylık Ortalama Toplam Ciro: {:.2f} ₺".format(df['Toplam Ciro'].mean()))
print("En Yüksek Net Ciro: {:.2f} ₺ (Ay: {})".format(df['Net Ciro'].max(), df.loc[df['Net Ciro'].idxmax(), 'Ay']))
print("Yıllık Brüt Ciro Toplamı: {:.2f} ₺".format(df['Brüt Ciro'].sum()))

# 4️⃣ Grafikler

plt.figure(figsize=(12, 6))
plt.bar(df['Ay'], df['Toplam Ciro'], color='skyblue')
plt.title('Aylara Göre Toplam Ciro (₺)')
plt.xlabel('Ay')
plt.ylabel('Ciro')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 6))
plt.plot(df['Ay'], df['Net Ciro'], marker='o', label='Net Ciro')
plt.plot(df['Ay'], df['Brüt Ciro'], marker='s', label='Brüt Ciro')
plt.title('Net ve Brüt Ciro Karşılaştırması (₺)')
plt.xlabel('Ay')
plt.ylabel('Ciro')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 6))
plt.plot(df['Ay'], df['Toplam Satış Adedi'], color='green', marker='^')
plt.title('Aylara Göre Satış Adedi')
plt.xlabel('Ay')
plt.ylabel('Satış Adedi')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# 5️⃣ Basit Talep Tahmini - 3 aylık hareketli ortalama ile toplam ciro tahmini
def hareketli_ortalama_tahmin(df, kolon='Toplam Ciro', pencere=3):
    """
    Basit hareketli ortalama ile gelecek ay tahmini.
    :param df: Veri DataFrame'i
    :param kolon: Tahmin yapılacak sütun
    :param pencere: Ortalama için kaç ay alınacak
    :return: Tahmini değer (float)
    """
    return df[kolon].rolling(window=pencere).mean().iloc[-1]
tahmini_talep = hareketli_ortalama_tahmin(df)
print(f"\3 aylık hareketli ortalama ile gelecek ayın tahmini toplam cirosu: {tahmini_talep:.2f} ₺")
