mport random
import string

def parol_yaratuvchi():
    print("--- Professional Parol Yaratuvchi tizim ---")
    
    uzunlik = int(input("Parol nechta belgidan iborat bo'lsin? (Kamida 8): "))
    
    if uzunlik < 8:
        print("Xavfsizlik uchun parol uzunligi kamida 8 bo'lishi kerak!")
        return
    
    harflar = string.ascii_letters  
    sonlar = string.digits          
    belgilar = string.punctuation   
    
    barcha_belgilar = harflar + sonlar + belgilar
    
    # Tutuq belgisini olib tashladik: parol_royxati
    parol_royxati = random.sample(barcha_belgilar, uzunlik)
    
    tayyor_parol = "".join(parol_royxati)
    
    print("\nSiz uchun xavfsiz parol yaratildi:")
    print(tayyor_parol)
    print("-" * 38)

parol_yaratuvchi()
