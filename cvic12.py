# 12. cvicenie
# student: Denys Klymiv
# datum: 4.11.2025

class Zlomok:
    def __init__(self, citatel, menovatel):
        self.citatel = citatel
        self.menovatel = menovatel

    def vypis(self):
        print(f'zlomok je {self.citatel}/{self.menovatel}')

    def __str__(self):
        return f'{self.citatel}/{self.menovatel}'

    def float(self):
        return round(self.citatel / self.menovatel, 2)
    
#########

class Body:
    def __init__(self):
        self.stav = 0

    def pridaj(self):
        self.stav += 1

    def uber(self):
        self.stav -= 1

    def kolko(self):
        return self.stav

##########

class Kniha:
    def __init__(self, autor, titul):
        self.autor = autor
        self.titul = titul
        self.vydavatel = ''
        self.rok = ''

    def nastav_vydavatela(self, vydavatel):
        self.vydavatel = vydavatel

    def nastav_rok(self, rok):
        self.rok = rok

    def vypis(self):
        text = 'Kniha: ' + self.autor + ': ' + self.titul
        if self.vydavatel != '':
            text += ', ' + self.vydavatel
        if self.rok != '':
            text += ', ' + str(self.rok)
        print(text)

##########

class Obdlznik:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __str__(self):
        return 'Obdlznik(' + str(self.a) + ', ' + str(self.b) + ')'

    def obsah(self):
        return self.a * self.b

    def obvod(self):
        return 2 * (self.a + self.b)

    def zmen_velkost(self, pomer):
        self.a = self.a * pomer
        self.b = self.b * pomer

    def kopia(self):
        return Obdlznik(self.a, self.b)
