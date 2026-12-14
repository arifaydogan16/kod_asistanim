#Soru 2: Kullanıcıdan kart bakiyesini (float) ve sayıyı alın. 
# Program henüz if kullanmadan şu soruların cevabını
#  True/False olarak yazdırsın:
#	Bakiye 20 TL'lik bir biniş için yeterli mi?
#	Girilen sayı çift mi? (sayi % 2 == 0)
#	Bakiye yeterli ve sayı çift mi?

bakiye = float(input("Kart bakiyeniz (TL): "))
sayi = int(input("Bir sayı giriniz: "))
binis_ucreti = 20

bakiye_yeterli_mi = bakiye >= binis_ucreti
cift_mi = sayi % 2 == 0

print("Bakiye yeterli mi?", bakiye_yeterli_mi)
print("Sayı çift mi?", cift_mi)
print("İkisi birden doğru mu?", bakiye_yeterli_mi and cift_mi)