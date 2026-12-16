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


#Siia tulevad mõned globaalsed muutujad, mida vajan ühes ja/või teises kohas:
suva_algus = 60
suva_lõpp = 200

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

def mängu_lõpp(ekraan,ala, punktid):
    font = pg.font.Font(None, min(ala.height//10, ala.width//25))
    if punktid >10: #punktid==skoor, ehk kui üle kümne punkti saadud siis on võit käes, kuid mäng kestab ikka nii kaua kui mängija vastu peab
        text = font.render("Oled õppinud tuvisid taltsutama, + Aura", True, "white")
        punktid = 1
    else: #arusaav, mis siin toimub 
        text = font.render("Tuvid on pettunud sinus, kas sa üldse proovisid? suht - aura", True, "white")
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
            
                

class Lind():
    """
    siia tuleb linnuga seotud kood, mis paneb ta lendama ja ilus olema ja muud toredat.
    muutujad:
    funktsioonid: init, hüppa, uuenda, joonista
    muud tähtsat:
    """
    def __init__(self, x,y):
        try:
            self.pilt, self.lind = load_png("linnupilt.png") #ükspäev tuleb siia linnukesest pilt, tehtud (gemini, kahjuks)
            self.lind = pg.Rect((100,300),(40,40))
            self.pilt=pg.transform.scale(self.pilt, (self.lind.width, self.lind.height))
            self.hitbox = self.lind.inflate(-15,-15)
        except:
            self.lind = pg.Rect((100,300),(40,40))
            self.pilt= pg.Surface((30,30), pg.SRCALPHA)
            self.pilt.fill((255,255,0))
            self.hitbox = self.lind.inflate(-15,-15)
        self.lind.topleft = (x,y)
        self.kiirus_y=float(0)
        self.grav=0.1
        
    def hüppa(self): #paneb linnu tõusma
        self.kiirus_y=-3.5
    
    def uuenda(self, ala): #liigutab lindu ja kontrollib, et lind ei oleks laes/põrandas, kui on siis lükkab mängu kinni ;D
        self.kiirus_y+=self.grav
        self.lind.y+=self.kiirus_y
        self.hitbox.center = self.lind.center
        self.lind.clamp_ip(ala)
        if self.lind.top==ala.top or self.lind.bottom==ala.bottom:
            self.kiirus_y=0
            self.grav=0
            return True
        return False
    
    def joonista(self, ekraan): #Joonistab linnukese iga kaader ekraanile ja ka tegeleb linnu pööramisega vastavalt vertikaalsele kiirusele
        nurk = max(-65,-self.kiirus_y*8)
        pööratud = pg.transform.rotate(self.pilt, nurk)
        pööratudRect=pööratud.get_rect(center = self.lind.center)
        ekraan.blit(pööratud, pööratudRect)



class torupaar():
    """
    Siia tuleb torudele omadele loogika jm siuke, Lisaks ka liigutamine jpt asjad
    funktsioonid: init, uuenda, joonista, põrkaja, loe 
    muutujad: ala, ekraan, self, vahe, suva_algus/lõpp
    muud tähtsat: 
    """
    def __init__(self, x, ala, vahe=120): #algne setup, pildiga sidumine (kui on)
        suvaline_kõrgus = random.randint(suva_algus, suva_lõpp)
        self.x = x
        self.lugeja = pg.Rect((x + 25, 0), (25, ala.height))
        self.loetud = False
        self.alumine = pg.Rect((x, 300), (75, 150))
        self.ülemine = pg.Rect((x, 100), (75, 100))
        self.alumine.height = suvaline_kõrgus
        self.alumine.bottom = ala.bottom
        self.ülemine.top = ala.top
        self.ülemine.height = self.alumine.top - vahe
        try:
            pilt, _ = load_png("torupilt_viin.png") #lauaviin <3
            # Kui pildil on valge taust, muudame selle läbipaistvaks
            if pilt.get_at((0, 0)) == (255, 255, 255, 255):
                pilt.set_colorkey((255, 255, 255))
                mask = pg.mask.from_surface(pilt)
            else:
                mask = pg.mask.from_surface(pilt, 20)
            
            # Lõikame pildi täpselt pudeli tegelike piiride järgi välja
            piirid = mask.get_bounding_rects()
            if piirid:
                pilt = pilt.subsurface(piirid[0].unionall(piirid))

            max_toru = max(suva_lõpp, ala.height - suva_algus - vahe)
            uus_kõrgus = max(int(pilt.get_height() * (75 / pilt.get_width())), max_toru)
            self.skaleeritud1 = pg.transform.scale(pilt, (75, uus_kõrgus))
            self.skaleeritud2 = pg.transform.flip(self.skaleeritud1, False, True)
            self._uuenda_hitboxid()
        except:
            self.skaleeritud1 = None
            self.skaleeritud2 = None
            self.alumine_mask = None
            self.ülemine_mask = None

    def _uuenda_hitboxid(self):
        alumine_lõige = self.skaleeritud1.subsurface(
            (0, 0, self.skaleeritud1.get_width(), self.alumine.height)
        )
        ülemine_y = self.skaleeritud2.get_height() - self.ülemine.height
        ülemine_lõige = self.skaleeritud2.subsurface(
            (0, ülemine_y, self.skaleeritud2.get_width(), self.ülemine.height)
        )
        self.alumine_mask = pg.mask.from_surface(alumine_lõige, 20)
        self.ülemine_mask = pg.mask.from_surface(ülemine_lõige, 20)

    def uuenda(self, kiirus, ala, vahe=120): #liigutamine j värki
        kiirus = float(kiirus)
        self.x -= kiirus
        self.alumine.left = self.x
        self.ülemine.left = self.x
        self.lugeja.left = self.x + 25
        
        if (self.x + 50) < 0: #liigutame teisele poole ekraani ja määrame uue kõrguse
            self.x = ala.right
            self.alumine.height = random.randint(suva_algus, suva_lõpp)
            self.alumine.bottom = ala.bottom
            self.ülemine.top = ala.top
            self.ülemine.height = self.alumine.top - vahe
            self.loetud = False
            if self.skaleeritud1 is not None:
                self._uuenda_hitboxid()

    def joonista(self, ekraan): #Siin toimub püha blittimine ja muu joonistus
        if self.skaleeritud1 is None:
            pg.draw.rect(ekraan, (0, 255, 0), self.alumine)
        else:
            alumine_lõige = (0, 0, 75, self.alumine.height)
            ekraan.blit(self.skaleeritud1, self.alumine, alumine_lõige)

        if self.skaleeritud2 is None:
            pg.draw.rect(ekraan, (0, 255, 0), self.ülemine)
        else:
            algus_y = self.skaleeritud2.get_height() - self.ülemine.height
            ülemine_lõige = (0, algus_y, 75, self.ülemine.height)
            ekraan.blit(self.skaleeritud2, self.ülemine, ülemine_lõige)

    def põrkaja(self, lind_rect): #kontrollime, et kas lind on 9/11 teinud
        if self.alumine_mask is None or self.ülemine_mask is None:
            return self.alumine.colliderect(lind_rect) or self.ülemine.colliderect(lind_rect)

        lind_mask = pg.mask.Mask(lind_rect.size, fill=True)
        for toru_rect, toru_mask in (
            (self.alumine, self.alumine_mask),
            (self.ülemine, self.ülemine_mask),
        ):
            nihe = (lind_rect.left - toru_rect.left, lind_rect.top - toru_rect.top)
            if toru_mask.overlap(lind_mask, nihe) is not None:
                return True
        return False
    
    def loe(self, lind_rect): #loeme punkte ka!
        if self.lugeja.colliderect(lind_rect):
            if self.loetud == False:
                self.loetud = True
                return True
        return False

            


        

def main():
    """Tagastab skoori, mis mängija sai.
    saab veel veic mudida, et näidata mängijale lõpp-skoori ja siis kinni panna, või anda võimalus uuesti teha, lmk"""
    pg.init()
    #muutujate ala
    font=pg.font.SysFont("Arial", 36)
    algusfont=pg.font.SysFont("Arial", 25)
    ekraan = pg.display.set_mode((600, 400))
    kell = pg.time.Clock()
    ala=ekraan.get_rect()
    linnuke = Lind(100,200)
    torud = []
    torud.append(torupaar(400, ala))
    torud.append(torupaar(617, ala))
    torud.append(torupaar(834, ala))
    
    mäng_käib= True
    kiirus_x=float(1.0)
    skoor=0
    ootab= True
    
    #Startup screen
    
    ekraan.fill((135,206,235))
    linnuke.joonista(ekraan)
    for toru in torud:
        toru.joonista(ekraan)
    tekst=algusfont.render("Vajuta W, Space, või nool üles, et alustada!", True, "Red")
    tekstbox = tekst.get_rect(center=(300,40))
    ekraan.blit(tekst, tekstbox)
        
    pg.display.flip()
    #otsib vajutust
    while ootab:
        kell.tick(60)
        
        #tuvastuste ala
        
        for sündmus in pg.event.get():
            if sündmus.type==pg.KEYDOWN:
                if sündmus.key==pg.K_SPACE or sündmus.key==pg.K_w or   sündmus.key==pg.K_UP: 
                    linnuke.hüppa()
                    ootab = False
            if sündmus.type == pg.QUIT:
                mäng_käib=False
                ootab = False
    
    #game time
    while mäng_käib:
        #Ülesseadmise ala
        ekraan.fill((135,206,235))
        linnuke.joonista(ekraan)
        for toru in torud:
            toru.joonista(ekraan)
        tekst=font.render(str(skoor), True, "Red")
        tekstbox = tekst.get_rect(center=(300,40))
        ekraan.blit(tekst, tekstbox)
        
        pg.display.flip()
        kell.tick(60)
        
        #tuvastuste ala
        
        for sündmus in pg.event.get():
            if sündmus.type==pg.KEYDOWN:
                if sündmus.key==pg.K_SPACE or sündmus.key==pg.K_w or   sündmus.key==pg.K_UP: 
                    linnuke.hüppa()
            if sündmus.type == pg.QUIT:
                mäng_käib=False
        for toru in torud:
            if toru.põrkaja(linnuke.hitbox):
                kiirus_x=0
                linnuke.kiirus_y=0
                linnuke.grav=0
                mäng_käib=False
        
        for toru in torud:
            if toru.loe(linnuke.lind):
                skoor+=1
                kiirus_x=kiirus_x+0.1
        #liikumine
        for toru in torud:
            toru.uuenda(kiirus_x,ala)
        if linnuke.uuenda(ala):
            mäng_käib=False
    skoor = mängu_lõpp(ekraan,ala, skoor) #Kui tahame anda võimalust retry'da, siis ütle
    pg.event.pump()
    pg.quit()
    return skoor

if __name__== "__main__":
    print(main())
    sys.exit()

        
