#Mini CPU Akumulator Simulatoru

#Desteklenen komutlar:
#    LOAD X : X degerini akumulatore yukler.
#    ADD X  : Akumulatore X ekler.
#    SUB X  : Akumulatorden X cikarir.
#    MUL X  : Akumulatoru X ile carpar.
#    HALT   : Programi durdurur.


#Bu fonksiyon kodda hata oldugunda 0 dodurecek
def komut_coz(komut_satiri):
    parcalar = komut_satiri.strip().upper().split()

    if not parcalar:
        print("Bos komut girildi.")
        return 0,0

    islem = parcalar[0]

    if islem == "HALT":
        return islem, None

    if islem not in ("LOAD", "ADD", "SUB", "MUL"):
        print("Bilinmeyen komut!") 
        return 0,0  
    if len(parcalar)!=2:
        print("Bu komut bir sayi ile kullanilmali")
        return 0,0
    
    sayi = float(parcalar[1])

    return islem, sayi


def cpu_calistir(program):

    sayac = 0          # Program Counter: siradaki komutun indeksi
    kod = ""         # Instruction Register: o anki komut
    aku = 0         # Accumulator: islem degerinin tutuldugu yazmac

    print(f"Baslangic durumu: PC: {sayac} | Akumulator: {aku}")

    while sayac < len(program):
        # FETCH: PC'nin gosterdigi komutu al ve IR'ye koy.
        kod = program[sayac]
        sayac += 1

        # DECODE: Komutun ne oldugunu ve parametresini coz.
        islem, deger = komut_coz(kod)
        if islem==0:
            print("kod cozme hatasi")
            break

        if deger is not None:
            print(f"Islem degeri: {deger}")

        # EXECUTE: Komutu uygula.
        if islem == "LOAD":
            aku = deger
            print(f"Akumulator'e {deger} yuklendi.")
        elif islem == "ADD":
            aku += deger
            print(f"Akumulator'e {deger} eklendi.")
        elif islem == "SUB":
            aku -= deger
            print(f"Akumulator'den {deger} cikarildi.")
        elif islem == "MUL":
            aku *= deger
            print(f"Akumulator, {deger} ile carpildi.")
        elif islem == "HALT":
            print(f"Durum: PC: {sayac} | Akumulator: {aku}")
            break

        print(f"Adim sonu durumu: PC: {sayac} | Akumulator: {aku}")

    print(f"\nSon durum: PC: {sayac} | Akumulator: {aku}")


#Asagideki 6 kod monitore bilgilendirici notlar yazar
print("=== Mini CPU Akumulator Simulatoru ===\n")
print("Komutlar: LOAD X, ADD X, SUB X, MUL X, HALT\n")
print("En fazla 20 komut girebilirsiniz.\n")
print("ornek: LOAD 10\n")
print("Deger kismina sadece tam sayi giriniz\n")
print("Lutfen komutlari belirtilen sekilde basta ve sonda boskluk olmadan giriniz \n")

program = []
komut_sayisi = int(input("\nKac komut girmek istiyorsunuz? (1-20): "))

if not 1 <= komut_sayisi <= 20:
    print("Komut sayisi 1 ile 20 arasinda olmalidir.")

for i in range(komut_sayisi):
    komut = input(f"{i + 1}. komut: ")
    program.append(komut)
cpu_calistir(program)