#Bir video oyununda oynanan toplam süre saniye olarak tutuluyor.
# Kullanıcıdan saniyeyi alın, 
# saat – dakika – saniye biçiminde yazdırın.
# Sadece // ve % kullanın.
#İpucu: 1 saat = 3600 saniye, 1 dakika = 60 saniye

tsaniye = int(input("Toplam saniye: "))

saat = tsaniye // 3600
kalan = tsaniye % 3600
dakika = kalan // 60
saniye = kalan % 60

print(f"{tsaniye} saniye = {saat} saat {dakika} dakika {saniye} saniye")