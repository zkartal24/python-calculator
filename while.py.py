print("Basit Hesap Makinesi")

while True:
    print("\nİşlem Seçin")
    print("1 - Toplama")
    print("2 - Çıkarma")
    print("3 - Çarpma")
    print("4 - Bölme")
    print("5 - Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "5":
        print("Program sonlandırıldı.")
        break

    if secim in ["1", "2", "3", "4"]:
        sayi1 = float(input("Birinci sayıyı girin: "))
        sayi2 = float(input("İkinci sayıyı girin: "))

        if secim == "1":
            sonuc = sayi1 + sayi2
            print("Sonuç:", sonuc)

        elif secim == "2":
            sonuc = sayi1 - sayi2
            print("Sonuç:", sonuc)

        elif secim == "3":
            sonuc = sayi1 * sayi2
            print("Sonuç:", sonuc)

        elif secim == "4":
            if sayi2 == 0:
                print("Bir sayı sıfıra bölünemez.")
            else:
                sonuc = sayi1 / sayi2
                print("Sonuç:", sonuc)

    else:
        print("Geçersiz seçim yaptınız.")