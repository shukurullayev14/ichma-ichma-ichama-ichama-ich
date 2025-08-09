#1
a=int(input("son kiriting:"))
if a > 0:
    print("Siz kiritgan son musbat")
elif a==0:
    print("siz kiritgan son 0ga teng")
else:
    print("siz kiritgan son manfiy")
#2
a=int(input("yoshngizni kiriting"))
if a<=18:
    print("siz hali detskiysiz")
elif a<=18:
    print("siz mujik insonsiz")

else:
    print("siz chirigan odamsiz sizga qabr tayor")
#3
a=int(input("son kiriting"))
b=int(input("son kiriting"))
d=int(input("son kiriting"))
if a>=b and a>=d:
    print("pasidegi kota")
elif b>=a and d>=b:
    print("ortadigi kota")
elif b>=d and d>=a:
    print("tepadigi kota")
elif a==b==d:
    print("hama son teng")
#4
a=int(input("Bahoingizni kiriting:"))
if a ==5:
    print("A'lo")
elif a==4:
    print("Yaxshi")
else:
    print("Yomon")
#5
a=int(input("login yozing"))
if a == 12345689:
    print("hush kelibsiz")
elif a != 97654321:
    print("login notogri")
else:
    print