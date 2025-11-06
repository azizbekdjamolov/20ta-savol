#1.Ro‘yxatdagi sonlarning yig‘indisini hisoblovchi funksiya yozing.
def yigindi1(son):
    yigindi=0
    for son in royxat:
        yigindi=yigindi+son
    return yigindi
royxat=(1,3,5,7,4,7,73,8)
natija=yigindi1(royxat)
print(natija)
#2.Matn uzunligini qaytaruvchi funksiya yozing.
def uzunlik(matn):
    uzun=len(matn)
    print(uzun)
    return uzun
natija1=uzunlik("Lorem ipsum")
#3.Berilgan sonning faktorialini hisoblovchi funksiya yozing.
def factorial(son):
    natija=1
    for i in range(1,son+1):
        natija*=i
    print(natija)
factorial(5)
#4.N ta Fibonacci sonini hosil qilib qaytaruvchi funksiya yozing.
#5.Berilgan ro‘yxatdan faqat juft sonlarni qaytaruvchi funksiya yozing.
royxat1=[]
def juft(royxat):
    for son in royxat:
        if son%2==0:
            royxat1.append(son)
    return royxat1
royxat2=[1,2,5,3,6]
natija=juft(royxat2)
print(natija)
#6.So‘z palindrom ekanligini tekshiruvchi funksiya yozing.
def palindrom(soz):
    if soz==soz[::-1]:
        return "Togri"
    else:
        return "Xato"
print(palindrom("kiyik"))
#7.Sonni berilgan darajaga oshiruvchi funksiya yozing
def daraja(son,darajaga_oshirish):
    return son**darajaga_oshirish
print(daraja(2,3))
#8.Ismlar ro‘yxatini bosh harfi katta qilib qaytaruvchi funksiya yozing.
def kata(ism):
    return ism.capitalize()
print(kata("aziz"))
#9.Lug‘atdan eng katta qiymatni qaytaruvchi funksiya yozing.
def katta(lugat):
    return max(lugat.values())
m={"Aziz":2000,"Mustafo":3000}
print(katta(m))
#10.Ro‘yxatdagi qiymatlarni faqat bir martadan qaytaruvchi funksiya yozing.
def martta(royxat):
    natija = []
    for i in royxat:
        if i not in natija:
            natija.append(i)
    return natija
list1=[1,2,3,4,5,6,6,7]
print(martta(list1))
#11.Matndagi so‘zlar sonini hisoblovchi funksiya yozing.
def son(matn):
    return len(matn)
sozlar="Salom"
print(son(sozlar))
#12. Ro‘yxatdagi sonlarning o‘rtacha qiymatini qaytaruvchi funksiya yozing.
def ortacha_qiymat(son):
    return sum(royxat)/len(royxat)
royxat=1,2,3,4,5
print(ortacha_qiymat(royxat))
#13.Ikki matnni birlashtiruvchi funksiya yozing.
def birlashtirish(matn,matn1):
    return matn+matn1
matn="a"
matn1="ziz"
print(birlashtirish(matn,matn1))
#14.Ro‘yxatdan faqat musbat sonlarni qaytaruvchi funksiya yozing.
def musbat(son):
    royxat=[]
    for son in royxat1:
        if son>0:
            royxat.append(son)
    return royxat
royxat1=[1,2,3,-1,-4]
print(musbat(royxat1))
#15. Berilgan sonning barcha raqamlari yig‘indisini hisoblovchi funksiya yozing.
#16.Matndagi eng ko‘p uchraydigan harfni aniqlovchi funksiya yozing.
def eng_kop(matn):
    return max(matn, key=matn.count)
matn="Azizbek"
print(eng_kop(matn))
#17.Ikki ro‘yxat kesishmasini qaytaruvchi funksiya yozing.
def kesishma(royxat1, royxat2):
    natija=[]
    for element in royxat1:
        if element in royxat2 and element not in natija:
            natija.append(element)
    return natija
royxat1=[1,2,3,4,5]
royxat2=[5,2,7,6,9]
print(kesishma(royxat1,royxat2))
#18.Son tub ekanligini tekshiruvchi funksiya yozing.
def tub_son(son):
    if son%2!=0:
        return "tub son"
print(tub_son(7))
#19.Ro‘yxatni tartiblab, undagi unikal qiymatlarni qaytaruvchi funksiya yozing.
def bitta_tartiblangan(royxat):
    natija=[]
    for element in sorted(royxat):
        if element not in natija:
            natija.append(element)
    return natija
set1=[1,2,6,4,8,3,3,2]
print(bitta_tartiblangan(set1))
#20. Foydalanuvchidan ism va baholar ro‘yxatini olib, o‘rtacha bahosini hisoblab qaytaruvchi funksiya yozing.
def ism_baho():
    ism=input("Ismingizni kiriting: ")
    baho=int(input("Bahoingizni kiriting: "))
    baho1=int(input("Bahoingizni kiriting: "))
    baho2=int(input("Bahoingizni kiriting: "))
    qoshish=baho+baho1+baho2
    return ism,qoshish/3
print(ism_baho())