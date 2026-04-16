class India:
    def cap(self):
        print("The capital is Dehli")
    def lang(self):
        print("The Main language is hindi")
    def type(self):
        print("It is a developing country")
class USA:
    def cap(self):
        print("\nThe capital is Washington")
    def lang(self):
        print("The Main language is English")
    def type(self):
        print("It is a developed country")

ind=India()
usa=USA()

for i in (ind, usa):
    i.cap()
    i.lang()
    i.type()