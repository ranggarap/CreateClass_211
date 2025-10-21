class PersegiPanjang:
    def __int__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return 2 * (self.panjang + self.lebar)
    def __str__(self):
        return f"PersegiPanjang , panjang {self.Panjang} cm, dan lebar {self.lebar} cm"
    

try :
    panjang_input = int (input("Masukan Panjang (cm):"))
    lebar_input = int (input("Masukan lebar (cm):"))

    pp = PersegiPanjang(panjang_input, lebar_input)
    print ("Keliling:", pp.keliling(), "cm")
    print ("Luas:", pp.luas(), "cm^2")
    

except ValueError:
        print ("input harus berupa angka!!!!!!!!!!!!!!!!!!!")
