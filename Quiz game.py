#BUATKAN SEBUAH FILE DENGEN QUIZ GAME, DENGAN KIRA KIRA 
#5 SOAL 5 JAWABAN MASING MASING MENGGUNAKAN ARRAY PILIHAN GANDA
# SOAL MENGGUNAKAN ARRYA BIASA PERTANYAAN 2D ARRAY
#MINTAKAN OUTPUT DAN BUATKAN KESIMPULAN DI BAGIAN AKHIR

questions = ["Manakah kalimat di bawah ini yang merupakan kalimat majemuk setara?",
            "Hasil dari 15 × (2 + 3) – 10 adalah...",
            "Bagian dari tumbuhan yang berfungsi menyerap air dan mineral dari tanah adalah...",
            "Yang termasuk hasil dari kegiatan ekonomi di bidang agraris adalah...",
            "Siapakah penemu lampu pijar?"]  

answers = [["a. Ketika hujan turun, anak-anak tetap bermain di luar.", 
            "b. Ibu memasak nasi sementara ayah menyapu halaman.",
            "c. Karena sakit, ia tidak masuk sekolah.",
            "d. Meskipun lelah, dia tetap belajar.",
            "e. Walaupun sibuk, dia tetap datang ke acara itu."],
            ["a. 65", "b. 70", "c. 75", "d. 80", "e. 85"],
           ["a. Batang", "b. Daun", "c. Akar", "d. Bunga", "e. Buah"],
           ["a. Tekstil", "b. Sayur dan buah", "c. Mobil", "d. Baja", "e. Plastik"],
           ["a. Nikola Tesla", "b. Alexander Graham Bell", "c. Isaac Newton", "d. Thomas Alva Edison", 
           "e. Albert Einstein"]]

# t = []
a = ("a","b","c","d","e")
counter = 0
for question in questions:
    print("-----------")
    print(question)
    for answer in answers[counter]:
        print(answer)
        
    ans=input("Input the answer").lower()
    # t.append(ans)
    if ans == a[counter]:
        print(f"That's right the answer is {ans}")
    else:
        print(f"Nope, the answer is ,{a[counter]}")
            
    counter+=1
    