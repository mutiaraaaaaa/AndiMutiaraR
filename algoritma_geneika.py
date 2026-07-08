import random

TARGET = "MALLA"

kamus = [
    "BALLA",
    "RALLA",
    "BOLLA",
    "BALLO",
    "CALLA",
    "BALLE",
    "SALLA",
    "KULLE",
    "MALLI",
    "DALLE"
]

populasi = kamus.copy()
generasi = 1
fitness = []
probabilitas = []
interval = []

parent1 = ""
parent2 = ""

child1 = ""
child2 = ""

hasil_mutasi = ""

def hitung_fitness(kata):
    benar = 0
    for i in range(len(TARGET)):
        if kata[i] == TARGET[i]:
            benar += 1
    fitness_benar = benar / len(TARGET)
    return fitness_benar, benar

def menu_1_kamus():
    print()
    print("="*50)
    print(f"%-5s %-20s" % ("No", "Kata"))
    print("="*50)
    for i, kata in enumerate(kamus, start=1):
        print(f"%-5s %-20s" % (i, kata))
    print("="*50)

def menu_2_cari():
    kata = input("Masukkan kata: ").upper()
    print()
    if kata == TARGET:
        print(f"Target yang dicari => {TARGET}")
        if TARGET in kamus:
            print("Target ditemukan di dalam kamus!")
        else:
            print("Target tidak ada di kamus.")
            print("Algoritma Genetika diperlukan untuk menemukan target.")
    elif kata in kamus:
        print("Kata ditemukan dalam kamus.")
    else:
        print("Kata tidak ditemukan.")
    print()

def menu_4_tampilkan_populasi():
    print()
    print("="*50)
    print(f"%-5s %-20s" % ("No", "Populasi Awal"))
    print("="*50)
    for i, kata in enumerate(populasi, start=1):
        print(f"%-5s %-20s" % (i, kata))
    print("="*50)

def menu_5_hasil_fitness():
    global fitness
    fitness = []
    total = 0
    
    print()
    print("="*50)
    print("HASIL PERHITUNGAN FITNESS GENERASI -", generasi)
    print("="*50)
    print(f"%-5s %-15s %-15s %-10s" % ("No", "Individu", "Huruf Benar", "Fitness"))
    print("="*50)
    
    for i, kata in enumerate(populasi, start=1):
        fitness_val, benar = hitung_fitness(kata)
        fitness.append(fitness_val)
        total += fitness_val
        
        print(f"%-5s %-15s %-15s %-10s" % (
            i,
            kata,
            benar,
            f"{fitness_val:.4f}"
        ))
    print("="*50)
    print(f"Total Fitness : {total:.4f}")
    print("="*50)

def menu_6_seleksi_roulette():
    global probabilitas, interval, parent1, parent2
    
    if not fitness:
        # Jika belum dihitung, hitung otomatis agar tidak error
        menu_5_hasil_fitness()
        
    probabilitas = []
    interval = []
    total_fitness = sum(fitness)
    kumulatif = 0.0
    
    print()
    print("="*75)
    print("PROSES SELEKSI ROULETTE WHEEL GENERASI -", generasi)
    print("="*75)
    print(f"%-5s %-12s %-10s %-15s %-25s" % ("No", "Individu", "Fitness", "Probabilitas", "Interval"))
    print("="*75)
    
    for i in range(len(populasi)):
        peluang = fitness[i] / total_fitness if total_fitness > 0 else 0
        probabilitas.append(peluang)
        
        awal = kumulatif
        kumulatif += peluang
        
        if i == len(populasi) - 1:
            kumulatif = 1.0
            
        interval.append((awal, kumulatif))
        
        print(f"%-5s %-12s %-10s %-15s %-25s" % (
            i+1,
            populasi[i],
            f"{fitness[i]:.4f}",
            f"{peluang:.4f}",
            f"{awal:.4f} - {kumulatif:.4f}"
        ))
    print("="*75)
    
    r1 = random.random()
    r2 = random.random()
    
    print(f"Nilai Random Pertama: {r1:.4f}")
    print(f"Nilai Random Kedua: {r2:.4f}")
    print()
    
    for i in range(len(interval)):
        bawah, atas = interval[i]
        if bawah <= r1 < atas:
            parent1 = populasi[i]
            break
            
    for i in range(len(interval)):
        bawah, atas = interval[i]
        if bawah <= r2 < atas:
            parent2 = populasi[i]
            break
            
    print("Hasil Seleksi:")
    print(f"Parent 1: {parent1}")
    print(f"Parent 2: {parent2}")
    print("="*75)

def menu_7_crossover():
    global child1, child2
    
    if not parent1 or not parent2:
        print("\nSilakan lakukan seleksi terlebih dahulu (Menu 6)!")
        return
        
    print()
    print("="*50)
    print("PROSES CROSSOVER GENERASI -", generasi)
    print("="*50)
    
    print(f"Parent 1 : {parent1}")
    print(f"Parent 2 : {parent2}")
    print()
    
    titik = random.randint(1, len(TARGET) - 1)
    print(f"Titik potong crossover : {titik}")
    print()
    
    child1 = parent1[:titik] + parent2[titik:]
    child2 = parent2[:titik] + parent1[titik:]
    
    print(f"Child 1 : {child1}")
    print(f"Child 2 : {child2}")
    print("="*50)

def menu_8_mutasi():
    global hasil_mutasi
    
    if not child2:
        print("\nSilakan lakukan crossover terlebih dahulu (Menu 7)!")
        return
        
    hasil_mutasi = child2
    posisi_salah = []
    
    for i in range(len(TARGET)):
        if hasil_mutasi[i] != TARGET[i]:
            posisi_salah.append(i)
            
    print()
    print("="*50)
    print("PROSES MUTASI GENERASI -", generasi)
    print("="*50)
    
    if len(posisi_salah) == 0:
        print("Tidak ada gen yang perlu dimutasi.")
        return
        
    posisi = random.choice(posisi_salah)
    sebelum = hasil_mutasi
    
    list_mutasi = list(hasil_mutasi)
    list_mutasi[posisi] = TARGET[posisi]
    hasil_mutasi = "".join(list_mutasi)
    
    fitness_m, benar = hitung_fitness(hasil_mutasi)
    
    print(f"Posisi Mutasi : Gen ke-{posisi + 1}")
    print(f"Sebelum Mutasi : {sebelum}")
    print(f"Hasil Mutasi : {hasil_mutasi}")
    print()
    print(f"Jumlah Huruf Benar : {benar}")
    print(f"Fitness : {fitness_m:.4f}")
    print("="*50)

def menu_9_generasi_baru():
    global generasi, populasi
    
    if not child1 or not hasil_mutasi:
        print("\nSilakan lakukan crossover dan mutasi terlebih dahulu!")
        return False
        
    print()
    print("="*50)
    print("GENERASI BARU (GENERASI -", generasi, ")")
    print("="*50)
    print(f"%-10s %-12s %-15s %-10s" % ("Individu", "Kata", "Huruf Benar", "Fitness"))
    print("="*50)
    
    f1, b1 = hitung_fitness(child1)
    f2, b2 = hitung_fitness(hasil_mutasi)
    
    print(f"%-10s %-12s %-15s %-10s" % ("Child 1", child1, b1, f"{f1:.4f}"))
    print(f"%-10s %-12s %-15s %-10s" % ("Child 2", hasil_mutasi, b2, f"{f2:.4f}"))
    print("="*50)
    
    if hasil_mutasi == TARGET or child1 == TARGET:
        print("Status: Target BERHASIL DITEMUKAN!")
        return True
    else:
        print("Status: Target BELUM DITEMUKAN!")
        return False

def menu_3_jalankan_algoritma_genetika():
    global generasi, populasi
    
    print("\n" + "="*50)
    print("  MEMULAI JALANNYA ALGORITMA GENETIKA OTOMATIS  ")
    print("="*50)
    
    populasi = kamus.copy()
    generasi = 1
    
    while True:
        menu_5_hasil_fitness()
        
        if TARGET in populasi:
            print(f"\nTarget '{TARGET}' langsung ditemukan di populasi awal!")
            break
            
        menu_6_seleksi_roulette()
        menu_7_crossover()
        menu_8_mutasi()
        
        target_tercapai = menu_9_generasi_baru()
        
        if target_tercapai:
            print(f"\n[SUKSES] Target '{TARGET}' ditemukan pada generasi ke-{generasi}!")
            break
            
        populasi[0] = child1
        populasi[1] = hasil_mutasi
        generasi += 1
        
        input("\nTekan Enter untuk melanjutkan ke generasi berikutnya...")

def main():
    while True:
        print("\n=== MENU ALGORITMA GENETIKA ===")
        print("1. Tampilkan Kamus")
        print("2. Cari Kata")
        print("3. Jalankan Algoritma Genetika")
        print("4. Tampilkan Populasi")
        print("5. Hasil Fitness")
        print("6. Seleksi Roulette")
        print("7. Cross Over")
        print("8. Mutasi")
        print("9. Generasi Baru")
        print("10. Keluar")
        
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            menu_1_kamus()
        elif pilihan == "2":
            menu_2_cari()
        elif pilihan == "3":
            menu_3_jalankan_algoritma_genetika()
        elif pilihan == "4":
            menu_4_tampilkan_populasi()
        elif pilihan == "5":
            menu_5_hasil_fitness()
        elif pilihan == "6":
            menu_6_seleksi_roulette()
        elif pilihan == "7":
            menu_7_crossover()
        elif pilihan == "8":
            menu_8_mutasi()
        elif pilihan == "9":
            menu_9_generasi_baru()
        elif pilihan == "10":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()