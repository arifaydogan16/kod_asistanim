#Bir öğrencinin Adı soyadı,yazılı1 ve yazılı2 notları klavyeden girilecektir.
#Ortalaması hesaplanıp sonucu erkaran yazılacaktır. (CamelCase ile Değişken olsun)

adSoyad=input("Lütfen Ad ve Soyadınızı Giriniz...:")
ogrenciYaziliNotu1=int(input("Lütfen Yazılı 1 Sınav Notunu Giriniz...z:"))
ogrenciYaziliNotu2=int(input("Lütfen Yazılı 2 Sınav Notunu Giriniz...z:"))

ogrenciOrtalama=(ogrenciYaziliNotu1+ogrenciYaziliNotu2)/2

print("Değerli öğrencimiz ",adSoyad,"Yazılı Ortalamanız..:",ogrenciOrtalama ," dir. Teşekkürler.")
