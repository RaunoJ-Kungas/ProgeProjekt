try:
    import sys
    import random
    import math
    import os
    import getopt
    import pygame as pg
    from socket import *
    from pygame.locals import *
except ImportError:
    print(f"couldn't load module. {ImportError}")
    sys.exit(2)


def load_png(name): #Credit pygame tutorial 3.2
    """ Load image and return image object"""
    fullname = os.path.join(os.path.dirname(__file__),"data", name)
    try:
        image = pg.image.load(fullname)
        if image.get_alpha() is None:
            image = image.convert()
        else:
            image = image.convert_alpha()
    except:
        image = None
    return image

class Mängija():
    """Siia tuleb mängija klass ja vastavad funktsioonid, kokkupõrke kontroll toimub selle põhjal
    funktsioonid: init, rajavahetus, joonista, põrkur
    muud tähtsat: rajavahetus nõuab suunda, põrkur nõuab teist autot"""
    def __init__(self, ala):
        self.ala = ala
        self.kiirus = 0
        self.raja_keskpunktid = (
            self.ala.centerx - self.ala.width // 10,
            self.ala.centerx + self.ala.width // 10,
        )
        self.raja_indeks = 1
        self.rect = pg.Rect(
            0,
            ala.bottom - ala.height // 6,
            max(1, self.ala.width // 12),
            self.ala.height // 6,
        )
        self.rect.centerx = self.raja_keskpunktid[self.raja_indeks]
        self.hitbox = self.rect.inflate(-3,-5)
        self.hitbox.center = self.rect.center
        try:
            self.pilt = load_png("autojuht.png")
            self.skaleeritud = pg.transform.scale(self.pilt, (self.rect.width, self.rect.height))
        except:
            self.pilt = None
            self.skaleeritud = None
        
        

    def rajavahetus(self, suund):
        if suund.lower()=="vasak":
            self.raja_indeks = max(0, self.raja_indeks - 1)
        elif suund.lower() == "parem":
            self.raja_indeks = min(len(self.raja_keskpunktid) - 1, self.raja_indeks + 1)
        self.rect.centerx = self.raja_keskpunktid[self.raja_indeks]
        self.hitbox.centerx = self.rect.centerx

    def joonista(self, ekraan):
        if self.pilt != None:
            ekraan.blit(self.skaleeritud, self.rect)
        else:
            ekraan.fill("green", self.rect)

    def põrkur(self, auto):
        if self.hitbox.colliderect(auto.rect):
            self.raja_indeks = (
                len(self.raja_keskpunktid) - 1
                if self.raja_indeks == 0
                else 0
            )
            self.rect.centerx = self.raja_keskpunktid[self.raja_indeks]
            self.hitbox.centerx = self.rect.centerx
            return True
        return False
    
class Elud():
    def __init__(self, ala):
        self.ala = ala
        self.max = 100
        self.praegused = 100
        self.väline = pg.Rect((0,int(self.ala.height*0.05)), (self.ala.width //2, self.ala.height //10))
        self.sisemine = pg.Rect((0,0), (self.väline.width-5, self.väline.height-2))
        self.väline.centerx = self.ala.centerx
        self.sisemine.center = self.väline.center

    def löök(self):
        self.praegused -= 20
        self.sisemine.width = max((self.sisemine.width-int(self.väline.width-5)*0.2), 0)
        self.sisemine.center = self.väline.center
        return self.praegused

    def joonista(self, ekraan):
        ekraan.fill("black", self.väline)
        ekraan.fill("white", self.sisemine)

class Auto():
    def __init__(self, ala, pildid):
        self.ala = ala
        self.laius = max(1, self.ala.width // 12)
        self.kõrgus = max(1, self.ala.height // 6)
        self.parem = self.ala.centerx + self.ala.width // 10
        self.vasak = self.ala.centerx - self.ala.width // 10
        self.valik = random.choice([self.parem, self.vasak])
        self.rect = pg.Rect((self.valik, self.ala.top - self.kõrgus), (self.laius, self.kõrgus))
        self.rect.centerx = self.valik
        self.pilt = random.choice(pildid)
        try:
            if self.pilt is None:
                raise ValueError("Car image could not be loaded")
            self.skaleeritud = pg.transform.scale(self.pilt, (self.rect.width, self.rect.height))
        except:
            self.pilt = None
            self.skaleeritud = None
            self.värv = random.choice(["red", "blue", "white", "green"])

    def uuenda(self,praegune_kiirus):
        self.rect.y += praegune_kiirus

    def joonista(self, ekraan):
        if self.skaleeritud == None:
            ekraan.fill(self.värv, self.rect)
        else:
            ekraan.blit(self.skaleeritud, self.rect)

class Taust():
    def __init__(self, ala):
        self.ala = ala
        self.kiirus = self.ala.height *0.005
        
        laius = int(self.ala.width * 2.5)  # Katseta nt 1.5 kuni 1.8 vahel
        self.rect = pg.Rect((0, 0), (laius, 2 * self.ala.height))
        self.rect.centerx = self.ala.centerx  # Tsentreerib laiema pildi ekraanile
        
        try:
            self.pilt = load_png("sõidutaust.jpeg")
            self.skaleeritud = pg.transform.scale(self.pilt, (self.rect.width, self.rect.height))
        except:
            self.pilt = None
            self.skaleeritud = None


    def uuenda(self):
        self.rect.y = (self.rect.y + self.kiirus) % self.rect.height

    def joonista(self, ekraan):
        ekraan.fill("Pink")
        if self.pilt is not None:
            ekraan.blit(self.skaleeritud, self.rect)
            ekraan.blit(
                self.skaleeritud,
                (self.rect.x, self.rect.y - self.rect.height),
            )
        else:
            ekraan.fill("Pink")

def mängulõpp(ekraan, algus, ala):
    font = pg.font.Font(None, min(ala.height//10, ala.width//20))
    if (pg.time.get_ticks()-algus)//1000>=30: #punktid==bar.x, ehk kui progress on täis siis tuleb võiduteade
        text = font.render("Tubli, leidsid tee! ", True, "white")
        punktid = 1
    else: #arusaav, mis siin toimub 
        text = font.render("Ei jõudnud linnast välja, pead Pärnu jääma.", True, "white")
        punktid = 0
    text2 = font.render("Press any button to continue", True, "White")
    textbox2 = text2.get_rect()
    textbox = text.get_rect()
    textbox.center = ala.center
    textbox2.center = (ala.centerx, ala.height*0.75)
    ekraan.fill("black")
    ekraan.blit(text, (textbox))
    ekraan.blit(text2, (textbox2))
    pg.display.flip()
    lõpp=True
    pg.time.delay(1000)
    pg.event.clear() # puhastan event-järjekorra, et mäng pärast ootamist kinni ei läheks
    while lõpp: #et mäng läheks kinni kasutaja nupuvajutuse peale
        for event in pg.event.get(): 
            if event.type == pg.QUIT:
                lõpp=False
                return punktid
            if event.type == pg.KEYDOWN:
                lõpp=False
                return punktid
        

def main():
    pg.init()
    ekraan = pg.display.set_mode((600, 400))
    kell = pg.time.Clock()
    ala = ekraan.get_rect()
    mäng_käib= True
    mängija = Mängija(ala)
    autod = []
    taust = Taust(ala)
    bar = Elud(ala)
    autopildid = [load_png("auto1.png"), load_png("auto2.png"), load_png("auto3.png")]
    autod.append(Auto(ala, autopildid))
    algus = pg.time.get_ticks()
    autode_kaadrid = 0
    while mäng_käib:
        #setup ja tuvastused
        kell.tick(60)
        progress = min((pg.time.get_ticks() - algus) / 60000, 1)
        if progress >= 1:
            mäng_käib = False 
        praegune_kiirus = ala.height * (1 / 160 + progress * (1 / 100 - 1 / 160))
        intervall = round(90 - progress * 30)
        autode_kaadrid += 1
        if autode_kaadrid >= intervall:
            autod.append(Auto(ala, autopildid))
            autode_kaadrid = 0

        #eventide otsimine
        for event in pg.event.get():
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_d:
                    mängija.rajavahetus("parem")
                elif event.key == pg.K_a:
                    mängija.rajavahetus("vasak")
            if event.type == pg.QUIT:
                mäng_käib = False

        #vastutulevate autode loogika
        for auto in autod[:]:
            auto.uuenda(praegune_kiirus)
            if mängija.põrkur(auto):
                autod.remove(auto)
                if bar.löök() <= 0:
                    mäng_käib = False
            elif auto.rect.top > ala.bottom:
                autod.remove(auto)
            
        taust.uuenda()


        #joonistused
        taust.joonista(ekraan)
        for auto in autod:
            auto.joonista(ekraan)
        mängija.joonista(ekraan)
        bar.joonista(ekraan)
        pg.display.flip()
    
    return mängulõpp(ekraan, algus, ala)


if __name__ == "__main__":
    print(main())
        