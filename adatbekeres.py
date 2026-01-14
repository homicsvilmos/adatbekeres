import math

#1. feladat:
iranyitoszam = int(input("irányítószám: "))
varos = str(input("város: "))
kozterulet_neve = str(input("közterület neve: "))
kozterulet_jellege = str(input("közterület jellege: "))
hazszam = int(input("házszám: "))

print(iranyitoszam, varos, kozterulet_neve, kozterulet_jellege, hazszam)


#2. feladat:
vezeteknev1 = str(input("vezetéknév 1: "))
vezeteknev2 = str(input("vezetéknév 2: "))
keresztnev1 = str(input("keresztnév 1: "))
keresztnev2 = str(input("keresztnév 2: "))

print(vezeteknev1, keresztnev1",", vezeteknev1, kere

sztnev2)
print(vezeteknev2, keresztnev1",", vezeteknev2, keresztnev2)


#3. feladat:
havi = int(input("havi fizetés: "))

print("éves fizetés: ", havi * 12)


#4. feladat:
arfolyam = int(input("Euro árfolyama: "))
mennyisege = int(input("Euro mennyisége: "))

print(arfolyam * mennyisege)


#5. feladat:
a = int(input("téglalap a oldala: "))


b = int(input("téglalap b oldala: "))

print((a + b) * 2)
print(a * b)


#6. feladat:
r = int(input("kör sugara: "))

print("kör kerülete: " r * 2 * math.pi)
print("kör területe: " r**2 math.pi)


#7. feladat:
befogo_a = int(input("a befogó"))
befogo_b = int(input("b befogó"))

print((befogo_a**2 + befogo_b**2)**0.5)


#8. feladat:
ut = int(input("megtett út: "))
ido = int(input("eltelt idő: "))

print(ut / ido)


#9. feladat:
fogyasztas = int(input("az autó fogyasztása: "))
ar = int(input("üzemanyag ára: "))
ut_hossza = int(input("út hossza: "))

print("útköltség: ", ((fogyasztas / 100) * ut_hossza) * ar)


#10. feladat:
tomeg = int(input("testtömeg (kg): "))
magas = int(input("magasság (cm): "))
magas_m = magas / 100

print("TTI: ", tomeg / magas_m**2)