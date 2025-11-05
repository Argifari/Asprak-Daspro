

# # DEFINISI DAN SPESIFIKASI TYPE
# # type Point : <x : real, y : real>
# # {tipe data bentukan Point yang terdiri dari x absis dan y ordinat}
# type Point = tuple[float, float]

# # DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# # MakePoint : 2 real --> Point
# # {Fungsi yang membuat point}

# # Realisasi
# def MakePoint(x:float, y:float) -> Point:
#     return (x,y)

# # DEFINISIS DAN SPESIFIKASI SELEKTOR
# # GetAbsis : Point --> real
# # {mengambil absis x dari Point}
# # GetOrdinat : Point --> real
# # {Mengambil ordinat y dari Point}
# # Realisasi
# def GetAbsis(P) -> float:
#     return P[0]

# def GetOrdinat(P) -> float:
#     return P[1]

# # DEFINISI DAN SPESIFIKASI OPERATOR
# # Kuadran: Point -> integer
# # Kuadran(t) fungsi untuk mengembalikan kuadran
# def Kuadran(t: Point) -> int:
#     if GetAbsis(t) > 0:
#         if GetOrdinat(t) > 0:
#             return 1
#         else:
#             return 4
#     else:
#         if GetOrdinat(t) > 0:
#             return 2
#         else:
#             return 3
# print(Kuadran(MakePoint(-2,3)))

# def isEqualTitik(t1:Point, t2:Point)->bool:
#     return GetAbsis(t1) == GetAbsis(t2) and GetOrdinat(t1) == GetOrdinat(t2)

# print(isEqualTitik(MakePoint(2,4),MakePoint(2,4)))


# Nama File = add_recursively.py
# Pembuat = Muhammad Sirrul Irsyad
# Tanggal = 08 Oktober 2025
# Deskripsi = Menambahkan dua bilangan rekursif

# DEFINISI DAN SPESIFIKASI
# Add : 2 integer -> integer
#   {Add(A, B) menambahkan dua bilangan A dan B secara rekursif}

# REALISASI
def Add(A: int, B: int) -> int:
    if B == 0:
        return A
    elif B > 0:
        return Add(A + 1, B - 1)
    elif B < 0:
        return Add(A - 1 , B + 1 )

# Nama File: fibo.py
# Pembuat:Davin Ihza Pramudya
# Tanggal: 08 Oktober 2025
# Deskripsi: Menampilkan suku ke-n fibonacci dengan rekursif

# Definisi dan Spesifikasi
# fibo: integer -> integer
    #{fibo(n) adalah fungsi rekursif suku ke-n fibonacci}

# Realisasi
def fibo(n:int)->int:
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibo(n-2) + fibo(n-1)
    
# Nama File = min_recursively.py
# Pembuat = Davin Ihza Pramudya
# Tanggal = 08 Oktober 2025clear
# Deskripsi = Mengurangkan dua bilangan rekursif

# DEFINISI DAN SPESIFIKASI
# min: 2 integer -> integer
#   {min(A, B) menambahkan dua bilangan A dan B secara rekursif}

# REALISASI
def min(A: int, B: int) -> int:
    if B == 0:
        return A
    elif B > 0:
        return min(A - 1, B - 1)
    elif B < 0:
        return min(A + 1 , B + 1 )
    
print(min(1,2))
print(min(-1,2))

# Nama File = DeretKelipatan3.py
# Pembuat = Vito Aliffiano Royyandinova
# Tanggal = 08 Oktober 2025 clear
# Deskripsi = mengembalikan bilangan kelipatan 3 pada bilangan ke-n dimulai dari 3

# DEFINISI DAN SPESIFIKASI
# Kelipatan3: integer -> integer
#   {Kelipatan3(n) menambahkan bilangan 3 sampai ke-n}

# REALISASI
def Kelipatan3(n: int) -> int:
    if n == 0:
        return 0
    else:
        return 3+Kelipatan3(n-1)

# APLIKASI
print(Kelipatan3(5))    # -> 15
print(Kelipatan3(1))    # -> 3