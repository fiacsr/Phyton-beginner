#program hitung aritmatika

operator = str(input('pilih operator "tambah", "kurang", "kali" atau "bagi" '))
no1 = int(input("angka 1 "))
no2 = int(input("angka 2 "))

if operator == 'tambah':
    res = no1 + no2
elif operator == 'kurang':
    res = no1 - no2
elif operator == 'kali':
    res = no1 * no2
elif operator == 'bagi':
    res = no1 / no2

print (f'{operator} hasil dari {no1} dan {no2} adalah {res}')