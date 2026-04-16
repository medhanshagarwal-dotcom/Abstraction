import colorama
from colorama import Fore, init
init(autoreset=True)
class BMW:
    def type(self):
        print(f"{Fore.CYAN}It is a Luxury brand")
    def races(self):
        print(f"{Fore.LIGHTGREEN_EX}It competes in Nascar")
class Ferrari:
    def type(self):
        print(f"\n{Fore.LIGHTWHITE_EX}It is a Luxury brand")
    def races(self):
        print(f"{Fore.LIGHTMAGENTA_EX}It competes in F1")

bmw=BMW()
fer=Ferrari()

for i in (bmw, fer):
    i.type()
    i.races()
