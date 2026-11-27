
def bmi(berat_badan, hasil_final_tinggi_badan):
    hasil_bmi = berat_badan /  (hasil_final_tinggi_badan ** 2)
    return hasil_bmi

def pengubah_tinggi_badan(tinggi_badan):
    hasil_tinggi_badan = tinggi_badan / 100
    return hasil_tinggi_badan


lagi = 'y'

while lagi == 'y':
    berat = float(input('berapa beratnya(kg):  '))
    tinggi = float(input('berapa tingginya(cm): '))

    hasil_final_tinggi_badan = pengubah_tinggi_badan(tinggi)
    hasil_final_bmi = bmi(berat, hasil_final_tinggi_badan)

    if hasil_final_bmi < 18.5:
        print(f'bmi kamu {hasil_final_bmi} makan yang banyak ya')
    elif hasil_final_bmi < 25:
        print(f'bmi kamu {hasil_final_bmi} bagus pertahankan')
    elif hasil_final_bmi < 30:
        print(f'bmi kamu {hasil_final_bmi} lari yok')
    elif hasil_final_bmi < 35:
        print(f'bmi kamu {hasil_final_bmi} gym yok')
    elif hasil_final_bmi < 40:
        print(f'bmi kamu {hasil_final_bmi} bentar lagi sih ini')


    print('mau lagi gak?')
    print('kalo mau ketik y')
    print('klo gak ketik t')
    lagi = input('maunya apa ')

    if lagi == 't':
        break