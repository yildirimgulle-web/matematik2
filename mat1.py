import random
import colorama
from colorama import Fore
import matematik_1
sayi=int(input("Lütfen bir sayı giriniz"))
matematik_1.faktoriyel(sayi)
sayi1=int(input("Lütfen tabanı giriniz"))
sayi2=int(input("Lütfen yükseklik giriniz"))
print(Fore.GREEN,matematik_1.ucgenalan(sayi1,sayi2))