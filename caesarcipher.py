import pandas as pd

# 1️⃣ Excel dosyasını oku
file_path = r"D:\GİTHUB PROJE\NASAspacex.csv.xlsx"
df = pd.read_excel(file_path)

# 2️⃣ Sütun adlarını temizle (baş/son boşluk ve parantezleri kaldır)
df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace(r"[\(\)]", "", regex=True)
df.columns = df.columns.str.replace("  ", " ")  # çift boşlukları tek boşluk yap

# 3️⃣ Kullanıcıya mevcut sütunları göster
print("Available columns in your Excel file:")
for i, col in enumerate(df.columns):
    print(f"{i+1}: {col}")

# 4️⃣ Telemetry olarak şifrelemek istediğin sütunları burada seç
# Örnek: ilk 4 sütunu şifrele
telemetry_columns = df.columns[:4].tolist()  # istersen manuel de seçebilirsin

print("\nSelected telemetry columns to encrypt:")
print(telemetry_columns)

# 5️⃣ Basit Caesar şifreleme/çözme fonksiyonları
def caesar_encrypt(value, shift):
    if isinstance(value, (int, float)):
        return value + shift
    return value  # sayı değilse değiştirme

def caesar_decrypt(value, shift):
    if isinstance(value, (int, float)):
        return value - shift
    return value

# 6️⃣ Şifreleme anahtarı
key = 5

# 7️⃣ Şifreleme
encrypted_df = df.copy()
for col in telemetry_columns:
    encrypted_df[col] = encrypted_df[col].apply(lambda x: caesar_encrypt(x, key))

print("\nEncrypted Telemetry Data:")
print(encrypted_df.head())

# 8️⃣ Çözme
decrypted_df = encrypted_df.copy()
for col in telemetry_columns:
    decrypted_df[col] = decrypted_df[col].apply(lambda x: caesar_decrypt(x, key))

print("\nDecrypted Telemetry Data:")
print(decrypted_df.head())

# 9️⃣ CSV olarak kaydet
encrypted_df.to_csv("encrypted_telemetry.csv", index=False)
decrypted_df.to_csv("decrypted_telemetry.csv", index=False)
