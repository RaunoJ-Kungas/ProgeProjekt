try:
    import pygame as pg
    import random
    import math
    import sys
    import os
    from socket import *
    from pygame.locals import *
    import string
except ImportError as e:
    print("Midagi läks valesti", e)

def load_png(name): #Credit pygame tutorial 3.2
    """ Load image and return image object"""
    fullname = os.path.join(os.path.dirname(__file__),"data", name)
    #try:
    image = pg.image.load(fullname)
    if image.get_alpha() is None:
        image = image.convert()
    else:
        image = image.convert_alpha()
    #except FileNotFoundError:
       # print(f"Cannot load image: {fullname}")
        #raise SystemExit
    return image, image.get_rect()

class Klahvid():
    """Tegin klahvidele ka klassi, et neid oleks vb lihtsam hallata, reaalsuses ebavajalik
    funkt: __init__, uus_klahv
    muutujad: praegune_klahv, klahvi_nimi, ala, pilt, rect
    muud tähtsat: praegune_klahv on pg.key.key_code() väärtus, klahvi_nimi on string, mis on klahvi nimi, ala on pg.Rect, pilt on pg.Surface, rect on pg.Rect"""
    def __init__(self, ala):
        self.praegune_klahv = None
        self.klahvi_nimi = ""
        self.ala = ala
        self.font = pg.font.Font(None, ala.height//10)
        self.pilt = self.font.render(self.klahvi_nimi, True, (255,255,255))
        self.rect = self.pilt.get_rect(center=(self.ala.centerx, self.ala.centery))
        self.kast = self.rect.inflate(24, 14)

    def uus_klahv(self, bar):
        tähed = string.ascii_uppercase + string.digits #kõik võimalikud tähed ja numbrid (v.a täpitähed, tühik ja muud erimärgid)
        täht = tähed[random.randint(0,35)] #leiab suvalise
        self.praegune_klahv = pg.key.key_code(täht) #määrab suvalise
        self.klahvi_nimi = täht #muu jama
        self.pilt = self.font.render(self.klahvi_nimi, True, (255,255,255)) #aeg on surface luua :D
        self.rect = self.pilt.get_rect()
        self.kast = self.rect.inflate(24, 14)
        self.kast.center = (random.randint(int(self.ala.width*0.25),int(self.ala.width*0.75)),
                    random.randint(int(bar.väline.bottom + self.kast.height//2),int(self.ala.height*0.75))) #ufoporno 
        self.rect.center = self.kast.center #ja veel ufoporno

    def joonista(self, ekraan):
        ekraan.fill("black", self.kast)
        ekraan.blit(self.pilt, self.rect)

class Löögialune():
    def __init__(self, ala):
        self.ala = ala
        self.kõrgus = self.ala.height*0.9
        self.laius = self.ala.width//3
        self.taimer = 0
        self.rect = pg.Rect((self.ala.centerx, self.ala.centery), (self.laius, self.kõrgus))
        self.rect.center = self.ala.center
        self.rect.bottom = self.ala.bottom
        self.algnex = self.rect.centerx
        self.algney = self.rect.centery
        try:
            self.pilt, _ = load_png("mart2.png")
            self.skaleeritud = pg.transform.scale(self.pilt, self.rect.size)
        except:
            self.skaleeritud = None
            self.pilt = None

    def uuenda(self):
        if self.taimer >= 1:
            self.taimer -= 1
            self.rect.centerx = random.randint(-self.ala.centerx//60, self.ala.centerx//40) + self.algnex
            self.rect.centery = random.randint(-self.ala.centery//40, self.ala.centery//40) + self.algney

        else:
            self.rect.center = (self.algnex, self.algney)


    def pihta(self):
        self.taimer = 10
        self.rect.x -= random.randint(-int(self.ala.width*0.1), int(self.ala.width*0.3))
        self.rect.y += random.randint(int(self.ala.height//10), int(self.ala.height//5))

    def joonista(self, ekraan):
        if self.skaleeritud != None:
            ekraan.blit(self.skaleeritud, self.rect)
        else:
            pg.draw.rect(ekraan, "blue", self.rect)





class Käsi:
    """Siia tuleb käte liigutamise funktsioonid jm tähtis käte töö jaoks
    funktsioonid: init, uuenda, löök
    muutujad: käsi, skaleeritud, pilt, ala
    muud tähtsat: Hetkel veel käed kirjutatud välja kokku, kuid sen kalma :D,
    rusikas tuleb vasaku käe oma, parema oma on inverted vasak
    """
    def __init__(self, ala,x,suund):
        self.taimer=0
        käsi_laius = ala.width*0.33
        käsi_kõrgus = ala.height*0.33
        self.käsi = pg.Rect((x, ala.bottom-käsi_kõrgus), (käsi_laius, käsi_kõrgus))
        self.skaleeritud=None
        self.ala = ala
        self.suund = suund.lower()
        if suund.lower() == "vasak":
            self.suund = "vasak"
        if suund.lower() == "parem":
            self.suund = "parem"
        try:
            if suund.lower() == "vasak":
                self.pilt, _ = load_png("Peksja.png") #itch.io'st dino FPS sprited
            elif suund.lower() == "parem":
                self.pilt, _ = load_png("Peksja.png") #itch.io'st dino FPS sprited
                self.pilt = pg.transform.flip(self.pilt, True, False)
            self.skaleeritud=pg.transform.scale(self.pilt, self.käsi.size)
        except:
            self.pilt = None
            self.skaleeritud = None
        self.originaal_center = self.käsi.center
        self.pööratud = self.skaleeritud
    
    def uuenda(self):
        if self.taimer>=1:
            self.taimer-=1
        if self.taimer ==0:
            self.käsi.center = self.originaal_center
            self.pööratud = self.skaleeritud
        
        
    
    def löök(self):
        self.taimer=15
        self.käsi.centerx = self.ala.centerx-random.randint(-25,30)
        self.käsi.centery = self.ala.centery-random.randint(-25,30)
        if self.pilt != None:
            skaleeritud = self.skaleeritud
            if self.suund == "vasak":
                self.pööratud = pg.transform.rotate(skaleeritud, -45)
            elif self.suund == "parem":
                self.pööratud = pg.transform.rotate(skaleeritud, 45)

    
    def joonista(self, ekraan):
        if self.pilt != None:
            ekraan.blit(self.pööratud, self.käsi)
        else:
            pg.draw.rect(ekraan, "red", self.käsi)


class Progressbar():
    """ Siia tuleb progress bar sellel mängul.
    funktsioonid: init, uuenda, löök, joonista
    muutujad: self, ala, väline_kõrgus/laius, sisemine_kõrgus/laius, 
    muud tähtsat: Sen veic ufoporno
    mille põhjal tuleb parema või vasaku löök
    """
    def __init__(self, ala):
        self.x=30
        self.väline_laius = ala.width*0.5
        self.väline_kõrgus = ala.height*0.1
        self.väline = pg.Rect((ala.width*0.25, ala.height*0.1), (self.väline_laius, self.väline_kõrgus))
        self.sisemine_laius = ala.width*0.49
        self.sisemine_kõrgus = ala.height*0.09
        self.sisemine = pg.Rect((ala.width*0.26, ala.height*0.105), (self.sisemine_laius,self.sisemine_kõrgus))
        self.väline_pilt= pg.Surface((200,100), pg.SRCALPHA)
        self.väline_pilt.fill((255,255,0))
        self.loendur=0
    
    def uuenda(self):
        if self.x>0:
            self.x-=0.2
        self.sisemine.width = self.x/100 * self.sisemine_laius
    
    def löök(self):
        self.x+=4
    
    def joonista(self, ekraan):
        pg.draw.rect(ekraan, "white", self.väline)
        pg.draw.rect(ekraan, "red", self.sisemine)
    
def mängulõpp(punktid,ala, ekraan):
    font = pg.font.Font(None, min(ala.height//10, ala.width//20))
    if punktid >=100: #punktid==bar.x, ehk kui progress on täis siis tuleb võiduteade
        text = font.render("Tubli,andsid peksa sellele suvalisele inimesele! ", True, "white")
        punktid = 100
    else: #arusaav, mis siin toimub 
        text = font.render("said peksa, näeme haiglas", True, "white")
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
                return False
            if event.type == pg.KEYDOWN:
                lõpp=False
                return False
        
       
    

def main():
    pg.init()
    ekraan = pg.display.set_mode((600, 400))
    kell = pg.time.Clock()
    ala = ekraan.get_rect()
    bar = Progressbar(ala)
    parem = Käsi(ala, ala.width*0.75, "parem")
    vasak = Käsi(ala, 0, "vasak")
    try:
        taustapilt, _=load_png("bar2.jpg") #pärnus club globe, need kes teavad need teavad
        taustapilt= pg.transform.scale(taustapilt, ala.size )
    except:
        taustapilt = pg.Surface((ala.width,ala.height))
        taustapilt.fill("black")
    pg.display.flip()
    klahv = Klahvid(ala)
    klahv.uus_klahv(bar)
    mart = Löögialune(ala)
    mäng_käib = True
    voit = 0 #1 tähendab võitu, 0 kaotust
    while mäng_käib:
        ekraan.blit(taustapilt, (0,0))
        #tuvastused
        for event in pg.event.get():
            if event.type == pg.KEYDOWN:
                if event.key == klahv.praegune_klahv:
                    if bar.loendur%2 == 0:
                        parem.löök()
                    else:
                        vasak.löök()
                    bar.löök()
                    mart.pihta()
                    bar.loendur+=1
                    
                    if bar.loendur==5:
                        klahv.uus_klahv(bar)
                        bar.loendur=0
                        
            if event.type == pg.QUIT:
                mäng_käib = False
        
        #must do
        kell.tick(60)
        
        #uuendused
        bar.uuenda()
        parem.uuenda()
        vasak.uuenda()
        mart.uuenda()
        
        #joonistused
        mart.joonista(ekraan)
        parem.joonista(ekraan)
        vasak.joonista(ekraan)
        klahv.joonista(ekraan)
        bar.joonista(ekraan)
        pg.display.flip()
        if bar.x >= 100:
            mäng_käib = mängulõpp(bar.x, ala, ekraan)
            bar.x=1
            voit = 1
        elif bar.x <= 0:
            mäng_käib = mängulõpp(bar.x, ala, ekraan)
            bar.x=0
    pg.quit()
    return voit #1 on võit, 0 on kaotus (ka siis, kui aken keset mäng kinni pandi)

        
        
if __name__ == "__main__":
    print(main())