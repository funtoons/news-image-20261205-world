#!/usr/bin/env python3
"""World news of Saturday 5 December 2026 in one 1024x1024 PNG.
Python standard library only. Deterministic, offline.
"""
import os
import struct
import zlib

W = H = 1024
INK = (24, 24, 28)
PAPER = (247, 243, 232)
WHITE = (255, 255, 255)
RED = (178, 34, 42)
BLUE = (28, 74, 138)
TEAL = (18, 120, 116)
GOLD = (196, 132, 22)
GREEN = (52, 128, 62)
PURPLE = (104, 62, 140)
BROWN = (128, 82, 44)
GREY = (110, 112, 118)
SKY = (174, 214, 238)
SAND = (238, 220, 180)

REGION_COLORS = {
    "N AMERICA": BLUE, "LATIN AM": (196, 84, 30), "EUROPE": (44, 92, 168),
    "MID EAST": (168, 92, 18), "AFRICA": GREEN, "S ASIA": (190, 58, 92),
    "E ASIA": RED, "SE ASIA": TEAL, "OCEANIA": (36, 140, 170),
    "C ASIA+RUS": PURPLE, "GLOBAL": (70, 70, 84),
}

# n, region, field, date-label, headline, summary, scene, lon, lat
STORIES = [
 (1,"EUROPE","WAR","4 DEC","KYIV MALL HIT, 4 DEAD","Russian strike hits Obolon mall; German embassy damaged a day earlier.","cityfire",30.5,50.4),
 (2,"SE ASIA","WAR","4 DEC","PAPUA UNREST: 62 DEAD","Police: 69 hurt, 11,000 evacuated; 39 deaths in Wamena alone.","protest",138.9,-4.1),
 (3,"GLOBAL","MARKETS","4 DEC","BITCOIN BREAKS $50,000","First below $50k since Aug 2024 amid encryption-security fears.","coin",-40,28),
 (4,"MID EAST","WAR","4 DEC","HORMUZ TANKERS BURN","Iran says 3 tankers hit mines; US destroys mine-laying sea drone.","tanker",56.3,26.5),
 (5,"N AMERICA","ECONOMY","4 DEC","US LOSES 6,000 JOBS","November payrolls fall; unemployment dips to 4.0 percent.","chart",-98,39),
 (6,"S ASIA","ECONOMY","4 DEC","INDIA RAISES RATE TO 6%","RBI hikes 50bp as inflation breaches band; FY27 growth seen 7.5%.","bank",77.2,28.6),
 (7,"E ASIA","DIPLOMACY","4 DEC","KIM HOME FROM CHINA","First N Korean state visit to China in 44 years ends; Xi talks held.","train",126.0,40.5),
 (8,"LATIN AM","POLITICS","4 DEC","LEAFLET PLANE OVER HAVANA","Mystery plane drops freedom leaflets; Cuba scrambles military jet.","plane",-82.4,23.1),
 (9,"EUROPE","DIPLOMACY","4 DEC","40 NATIONS TARGET SHADOW FLEET","Paris talks vow more boardings of Russia-linked oil tankers.","fleet",2.3,48.9),
 (10,"MID EAST","WEATHER","4 DEC","GAZA STORM FLOODS 22,500 TENTS","Winter rain swamps camps; 5-year-old drowns near Khan Younis.","tents",34.3,31.4),
 (11,"AFRICA","HEALTH","4 DEC","CONGO EBOLA DEATHS PASS 6,000","Worst outbreak on record; vaccine trial starts in east.","virus",23.0,-2.5),
 (12,"E ASIA","SPACE","4 DEC","CHINA SATELLITE FIRED AT MISSILE","Shiyan-33 test in October revealed; hit success still unknown.","satellite",112,32),
 (13,"N AMERICA","COURTS","4 DEC","BOLTON GETS 6 MONTHS","Ex-adviser jailed for retaining classified information.","court",-76.9,39.0),
 (14,"EUROPE","ECONOMY","4 DEC","UK MINERS WIN 1.2BN PENSION POT","100,000 ex-miners gain about 18 pounds a week from April.","mine",-1.5,53.8),
 (15,"S ASIA","POLITICS","5 DEC","INDIA PASSES 33% WOMEN QUOTA BILLS","Parliament clears reservation and delimitation package.","parliament",78.5,21.0),
 (16,"SE ASIA","WEATHER","5 DEC","PALAWAN SOAKED BY LOW","50-100mm rain expected Saturday as low crosses S Philippines.","rain",117.5,10.0),
 (17,"OCEANIA","WEATHER","4 DEC","SYDNEY BAKES AT 41C","First major heatwave; total fire bans across Greater Sydney.","heat",151.2,-33.9),
 (18,"C ASIA+RUS","ENERGY","4 DEC","SAROV BLAST KILLS 5","Gunpowder detonates at nuclear-research centre; radiation normal.","factory",43.3,54.9),
 (19,"GLOBAL","CLIMATE","4 DEC","EL NINO STRONGEST SINCE 1950","WMO: near-100% chance it lasts through March 2027.","ocean",-150,0),
 (20,"LATIN AM","DIPLOMACY","4 DEC","MERCOSUR SUMMIT IN MONTEVIDEO","Milei-Lula rift and solo trade deals strain bloc unity.","flags",-56.2,-34.9),
 (21,"N AMERICA","TECH","4 DEC","NVIDIA SHARES DROP 8.7%","Filing delay reported after Huang Senate grilling on China chips.","chip",-122.0,37.4),
 (22,"EUROPE","TRANSPORT","4 DEC","ITALY STRIKE: 256 FLIGHTS AXED","General strike hits air and rail; 3,139 delays across Europe.","airport",12.5,41.9),
 (23,"MID EAST","POLITICS","4 DEC","GRENADE WOUNDS 3 LEBANESE SOLDIERS","Attack near Beirut airport amid Hezbollah Day of Rage protests.","protest",35.5,33.9),
 (24,"AFRICA","ECONOMY","4 DEC","ECOWAS FACES $873M SHORTFALL","Unpaid levies threaten peace operations and programmes.","money",-17.4,14.7),
 (25,"S ASIA","SCIENCE","4 DEC","4 CHEETAH CUBS BORN AT KUNO","Botswana mother lifts India cheetah count to 66.","cheetah",77.0,25.5),
 (26,"E ASIA","COURTS","4 DEC","US SCHOLAR MOVED TO YUNNAN JAIL","Min Zin transfer signals possible trial ahead of Xi-Trump meet.","jail",102.7,25.0),
 (27,"SE ASIA","DIPLOMACY","4 DEC","ASEAN URGED TO CUT JUNTA TIES","Lawmakers cite ICJ genocide ruling and fresh Myanmar airstrikes.","flags",96.2,19.8),
 (28,"OCEANIA","CLIMATE","4 DEC","FIJI: 55,000 SHORT OF WATER","El Nino drought bites Pacific islands, WMO warns.","island",178.0,-17.8),
 (29,"C ASIA+RUS","ECONOMY","4 DEC","CHINA-IRAN TRADE REROUTES INLAND","Hormuz disruption strains Central Asia rail and road links.","train",66.9,39.0),
 (30,"GLOBAL","SPACE","4 DEC","GAIA MAPS 2.8BN SOURCES","Milky Way catalogue finds 23 dormant black holes.","galaxy",10,72),
 (31,"N AMERICA","COURTS","4 DEC","FORT HOOD EXECUTION CLEARED FOR SAT","Supreme Court refuses stay for Nidal Hasan firing-squad sentence.","court",-97.7,31.1),
 (32,"N AMERICA","POLITICS","4 DEC","MINNESOTA RECOUNT FLIPS HOUSE SEAT","Jake Johnson win gives Democrats 260th House seat.","parliament",-92.5,44.0),
 (33,"N AMERICA","CULTURE","4 DEC","BILLIE HOLIDAY PARDONED","1947 narcotics conviction wiped, nearly 70 years after her death.","music",-73.9,40.8),
 (34,"LATIN AM","POLITICS","4 DEC","GONZALEZ RETURNS TO VENEZUELA","Exiled opposition leader comes home, reports say.","plane",-66.9,10.5),
 (35,"EUROPE","MIGRATION","4 DEC","EU AGREES 30,000 RELOCATIONS","2027 solidarity pool: 600M euros; Poland exempt again.","flags",4.4,50.8),
 (36,"EUROPE","AI","4 DEC","MACRON: KEEP HIRING THE YOUNG","Replacing juniors with AI is stupidity, president tells summit.","chip",2.3,48.9),
 (37,"MID EAST","DIPLOMACY","4 DEC","VANCE MEETS QATAR, UAE ON IRAN","Talks align messaging as Tehran signals dialogue conditions.","flags",51.5,25.3),
 (38,"AFRICA","POLITICS","5 DEC","GAMBIA VOTES FOR PRESIDENT TODAY","Saturday poll chooses successor; counting after close.","parliament",-16.6,13.4),
 (39,"AFRICA","FOOD","5 DEC","UN SEEKS $2.8BN FOR HORN HUNGER","Famine risk flashing red in Sudan, S Sudan and Somalia.","money",43.0,8.0),
 (40,"S ASIA","WEATHER","5 DEC","SNOW ENDS KASHMIR DRY SPELL","Rain in plains, fresh snow in upper reaches.","rain",74.8,34.1),
 (41,"E ASIA","TECH","5 DEC","CHINA AI TURNS FROM NVIDIA","Domestic chips train 285bn-parameter model, China Mobile says.","chip",116.4,39.9),
 (42,"SE ASIA","SCIENCE","5 DEC","SEMERU ASH, LEVEL III ALERT","Hot clouds roll down East Java volcano slopes.","volcano",112.9,-8.1),
 (43,"EUROPE","SPORT","4 DEC","SINDAROV HOLDS 5.5-3.5 CHESS LEAD","Game 9 draw in Geneva; Gukesh must chase with 5 games left.","chess",6.1,46.2),
 (44,"C ASIA+RUS","CRIME","4 DEC","SEC CHARGES FREEDOM HOLDING CEO","Turlov fraud case; company calls allegations groundless.","court",71.4,51.1),
 (45,"GLOBAL","CLIMATE","5 DEC","ANTARCTIC SEA ICE AT RECORD LOW","October extent 12% below average; ozone hole largest since 2015.","ice",0,-78),
]

FONT = {
"A":("01110","10001","10001","11111","10001","10001","10001"),
"B":("11110","10001","10001","11110","10001","10001","11110"),
"C":("01110","10001","10000","10000","10000","10001","01110"),
"D":("11100","10010","10001","10001","10001","10010","11100"),
"E":("11111","10000","10000","11110","10000","10000","11111"),
"F":("11111","10000","10000","11110","10000","10000","10000"),
"G":("01110","10001","10000","10111","10001","10001","01111"),
"H":("10001","10001","10001","11111","10001","10001","10001"),
"I":("01110","00100","00100","00100","00100","00100","01110"),
"J":("00111","00010","00010","00010","00010","10010","01100"),
"K":("10001","10010","10100","11000","10100","10010","10001"),
"L":("10000","10000","10000","10000","10000","10000","11111"),
"M":("10001","11011","10101","10101","10001","10001","10001"),
"N":("10001","11001","10101","10011","10001","10001","10001"),
"O":("01110","10001","10001","10001","10001","10001","01110"),
"P":("11110","10001","10001","11110","10000","10000","10000"),
"Q":("01110","10001","10001","10001","10101","10010","01101"),
"R":("11110","10001","10001","11110","10100","10010","10001"),
"S":("01111","10000","10000","01110","00001","00001","11110"),
"T":("11111","00100","00100","00100","00100","00100","00100"),
"U":("10001","10001","10001","10001","10001","10001","01110"),
"V":("10001","10001","10001","10001","10001","01010","00100"),
"W":("10001","10001","10001","10101","10101","10101","01010"),
"X":("10001","01010","00100","00100","00100","01010","10001"),
"Y":("10001","01010","00100","00100","00100","00100","00100"),
"Z":("11111","00001","00010","00100","01000","10000","11111"),
"0":("01110","10001","10011","10101","11001","10001","01110"),
"1":("00100","01100","00100","00100","00100","00100","01110"),
"2":("01110","10001","00001","00110","01000","10000","11111"),
"3":("11111","00010","00100","00010","00001","10001","01110"),
"4":("00010","00110","01010","10010","11111","00010","00010"),
"5":("11111","10000","11110","00001","00001","10001","01110"),
"6":("00110","01000","10000","11110","10001","10001","01110"),
"7":("11111","00001","00010","00100","01000","01000","01000"),
"8":("01110","10001","10001","01110","10001","10001","01110"),
"9":("01110","10001","10001","01111","00001","00010","01100"),
" ":("00000",)*7,
".":("00000","00000","00000","00000","00000","01100","01100"),
",":("00000","00000","00000","00000","01100","00100","01000"),
":":("00000","01100","01100","00000","01100","01100","00000"),
";":("00000","01100","01100","00000","01100","00100","01000"),
"'":("00100","00100","01000","00000","00000","00000","00000"),
"-":("00000","00000","00000","01110","00000","00000","00000"),
"/":("00001","00010","00010","00100","01000","01000","10000"),
"+":("00000","00100","00100","01110","00100","00100","00000"),
"%":("11001","11010","00010","00100","01000","01011","10011"),
"$":("00100","01111","10100","01110","00101","11110","00100"),
"(":("00010","00100","01000","01000","01000","00100","00010"),
")":("01000","00100","00010","00010","00010","00100","01000"),
"!":("00100","00100","00100","00100","00100","00000","00100"),
"?":("01110","10001","00001","00110","00100","00000","00100"),
"&":("01100","10010","10100","01000","10101","10010","01101"),
"=":("00000","00000","01110","00000","01110","00000","00000"),
}

class Canvas:
    def __init__(self):
        self.px = bytearray(bytes(PAPER) * W * H)
        self.clip = (0, 0, W, H)
    def set(self, x, y, c):
        if self.clip[0] <= x < self.clip[2] and self.clip[1] <= y < self.clip[3]:
            i = (y * W + x) * 3
            self.px[i:i+3] = bytes(c)
    def rect(self, x, y, w, h, c):
        x0, y0 = max(self.clip[0], x), max(self.clip[1], y)
        x1, y1 = min(self.clip[2], x + w), min(self.clip[3], y + h)
        row = bytes(c) * max(0, x1 - x0)
        for yy in range(y0, y1):
            i = (yy * W + x0) * 3
            self.px[i:i+len(row)] = row
    def frame(self, x, y, w, h, c, t=2):
        self.rect(x, y, w, t, c); self.rect(x, y+h-t, w, t, c)
        self.rect(x, y, t, h, c); self.rect(x+w-t, y, t, h, c)
    def line(self, x0, y0, x1, y1, c, t=2):
        steps = max(abs(x1-x0), abs(y1-y0), 1)
        for s in range(steps+1):
            x = x0 + (x1-x0)*s//steps; y = y0 + (y1-y0)*s//steps
            self.rect(x-t//2, y-t//2, t, t, c)
    def circle(self, cx, cy, r, c, fill=True):
        for yy in range(cy-r, cy+r+1):
            for xx in range(cx-r, cx+r+1):
                d = (xx-cx)**2 + (yy-cy)**2
                if (d <= r*r) if fill else (r*r-2*r < d <= r*r):
                    self.set(xx, yy, c)
    def poly(self, pts, c):
        ys = [p[1] for p in pts]
        for yy in range(min(ys), max(ys)+1):
            xs = []
            for i in range(len(pts)):
                x0, y0 = pts[i]; x1, y1 = pts[(i+1) % len(pts)]
                if (y0 <= yy < y1) or (y1 <= yy < y0):
                    xs.append(x0 + (yy-y0)*(x1-x0)//(y1-y0))
            xs.sort()
            for i in range(0, len(xs)-1, 2):
                self.rect(xs[i], yy, xs[i+1]-xs[i]+1, 1, c)
    def text(self, x, y, s, c=INK, scale=1):
        cx = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT["?"])
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit == "1":
                        self.rect(cx+gx*scale, y+gy*scale, scale, scale, c)
            cx += 6*scale
        return cx
    def text_w(self, s, scale=1):
        return len(s)*6*scale - scale
    def center(self, cx, y, s, c=INK, scale=1):
        self.text(cx - self.text_w(s, scale)//2, y, s, c, scale)

def wrap(s, chars):
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + (1 if cur else 0) + len(word) <= chars:
            cur = (cur + " " + word).strip()
        else:
            if cur: lines.append(cur)
            cur = word
    if cur: lines.append(cur)
    return lines

def person(cv, x, y, c, s=1):
    cv.circle(x, y, 3*s, (240, 200, 160))
    cv.rect(x-2*s, y+3*s, 5*s, 8*s, c)
    cv.line(x-2*s, y+11*s, x-4*s, y+17*s, INK, 2)
    cv.line(x+2*s, y+11*s, x+4*s, y+17*s, INK, 2)

def building(cv, x, y, w, h, c, accent):
    cv.rect(x, y, w, h, c); cv.frame(x, y, w, h, INK, 2)
    for wy in range(y+6, y+h-8, 11):
        for wx in range(x+5, x+w-7, 11):
            cv.rect(wx, wy, 6, 7, (255, 232, 150))
    cv.line(x+w//2, y, x+w//2, y-12, INK, 2)
    cv.poly([(x+w//2, y-12), (x+w//2+16, y-8), (x+w//2, y-4)], accent)

def scene(cv, x, y, w, h, kind, accent, seed):
    old = cv.clip; cv.clip = (x, y, x+w, y+h)
    try:
        _scene(cv, x, y, w, h, kind, accent, seed)
    finally:
        cv.clip = old

def _scene(cv, x, y, w, h, kind, accent, seed):
    cv.rect(x, y, w, h, SKY)
    cv.circle(x+w-22, y+16, 10, (250, 205, 70))
    for i, (cx, cy) in enumerate([(x+26, y+14), (x+w//2, y+10)]):
        cv.circle(cx, cy, 8, WHITE); cv.circle(cx+10, cy+2, 6, WHITE)
    ground_y = y + h - 14
    cv.rect(x, ground_y, w, 14, (120, 170, 100))
    mid = x + w//2
    if kind in ("cityfire", "factory", "airport", "bank", "parliament", "court", "jail", "mine"):
        building(cv, x+14, y+24, 44, h-38, (220, 214, 200), accent)
        building(cv, x+w-58, y+32, 40, h-46, (200, 206, 220), accent)
        if kind in ("cityfire", "factory"):
            for fx in (mid-16, mid, mid+16):
                cv.poly([(fx-9, ground_y), (fx, y+18), (fx+9, ground_y)], (232, 110, 30))
                cv.poly([(fx-5, ground_y), (fx, y+34), (fx+5, ground_y)], (250, 190, 60))
            cv.circle(mid, y+14, 11, GREY); cv.circle(mid+14, y+10, 8, GREY)
        elif kind == "parliament":
            cv.poly([(mid-30, ground_y), (mid, y+16), (mid+30, ground_y)], WHITE)
            cv.frame(mid-30, ground_y-4, 60, 4, INK, 2)
            for px in range(mid-24, mid+26, 12):
                cv.rect(px, y+34, 4, ground_y-y-38, (210, 210, 210))
        elif kind == "court":
            cv.poly([(mid-28, y+30), (mid, y+14), (mid+28, y+30)], SAND)
            for px in range(mid-22, mid+24, 11):
                cv.rect(px, y+30, 5, ground_y-y-30, WHITE)
            cv.line(mid-14, y+22, mid+14, y+22, INK, 3)
        elif kind == "jail":
            cv.rect(mid-26, y+22, 52, ground_y-y-22, (170, 174, 182))
            for px in range(mid-20, mid+22, 8):
                cv.line(px, y+22, px, ground_y, INK, 3)
        elif kind == "mine":
            cv.poly([(mid-34, ground_y), (mid, y+20), (mid+34, ground_y)], BROWN)
            cv.rect(mid-8, ground_y-22, 16, 22, INK)
            cv.line(mid, y+20, mid, ground_y-22, INK, 3)
            cv.circle(mid+22, y+30, 9, GOLD)
        elif kind == "bank":
            cv.circle(mid, y+34, 17, GOLD); cv.center(mid, y+30, "$", INK, 2)
            cv.poly([(mid-24, ground_y), (mid+24, ground_y), (mid+14, ground_y-12), (mid-14, ground_y-12)], GREEN)
        else:
            cv.poly([(mid-36, y+38), (mid+30, y+26), (mid+38, y+34), (mid-20, y+46)], WHITE)
            cv.poly([(mid-4, y+32), (mid+8, y+16), (mid+16, y+32)], accent)
            cv.line(x+10, ground_y-4, x+w-10, ground_y-4, INK, 3)
    elif kind in ("tanker", "fleet", "island", "ocean"):
        cv.rect(x, ground_y-18, w, 32, (52, 130, 190))
        for wx in range(x+8, x+w-10, 22):
            cv.line(wx, ground_y-8, wx+12, ground_y-12, WHITE, 2)
        cv.poly([(mid-42, ground_y-16), (mid+42, ground_y-16), (mid+30, ground_y+2), (mid-30, ground_y+2)], (70, 74, 84))
        cv.rect(mid-28, ground_y-30, 34, 14, RED if kind == "tanker" else TEAL)
        cv.rect(mid+12, ground_y-40, 16, 24, WHITE)
        cv.line(mid+20, ground_y-40, mid+20, ground_y-54, INK, 2)
        if kind == "tanker":
            cv.poly([(mid-6, ground_y-30), (mid+4, y+12), (mid+14, ground_y-30)], (232, 110, 30))
        if kind == "island":
            cv.poly([(x+16, ground_y-14), (x+44, ground_y-34), (x+72, ground_y-14)], SAND)
            cv.line(x+44, ground_y-30, x+40, ground_y-52, BROWN, 3)
            for dx, dy in [(-16,-6),(0,-10),(16,-6)]:
                cv.line(x+40, ground_y-52, x+40+dx, ground_y-52+dy, GREEN, 3)
        if kind == "ocean":
            cv.circle(mid-30, y+26, 14, (240, 120, 60))
            cv.text(mid+16, y+14, "+3.6C", RED, 1)
    elif kind in ("plane", "volcano", "rain", "heat", "ice", "galaxy", "satellite"):
        if kind == "plane":
            cv.poly([(x+16, y+42), (mid+34, y+26), (x+w-16, y+34), (mid+20, y+48)], WHITE)
            cv.poly([(mid-2, y+34), (mid+12, y+14), (mid+24, y+34)], accent)
            cv.poly([(x+18, y+42), (x+10, y+24), (x+28, y+38)], RED)
            for i in range(6):
                cv.rect(x+30+i*16, y+52+(i % 3)*7, 8, 10, WHITE)
            building(cv, x+w-52, ground_y-34, 34, 34, (220, 214, 200), accent)
        elif kind == "volcano":
            cv.poly([(mid-48, ground_y), (mid-10, y+22), (mid+10, y+22), (mid+48, ground_y)], (110, 96, 88))
            cv.poly([(mid-10, y+22), (mid+10, y+22), (mid+4, ground_y), (mid-4, ground_y)], (232, 90, 30))
            cv.circle(mid, y+12, 10, GREY); cv.circle(mid+16, y+8, 7, GREY)
            cv.poly([(x+12, ground_y), (x+30, ground_y-26), (x+48, ground_y)], GREEN)
        elif kind == "rain":
            cv.circle(mid-16, y+20, 15, (150, 160, 175)); cv.circle(mid+14, y+18, 13, (150, 160, 175))
            for rx in range(x+18, x+w-14, 16):
                cv.line(rx, y+38, rx-6, y+56, BLUE, 3)
            cv.rect(x, ground_y-6, w, 20, (70, 140, 200))
            cv.poly([(mid-30, ground_y-6), (mid, ground_y-30), (mid+30, ground_y-6)], BROWN)
        elif kind == "heat":
            cv.circle(mid, y+30, 20, (250, 170, 40))
            for dx, dy in [(-34,0),(34,0),(0,-34),(-24,-24),(24,-24)]:
                cv.line(mid+dx//2, y+30+dy//2, mid+dx, y+30+dy, (232, 110, 30), 3)
            building(cv, x+12, ground_y-36, 36, 36, (230, 220, 200), accent)
            cv.poly([(x+w-52, ground_y), (x+w-34, ground_y-30), (x+w-16, ground_y)], (200, 120, 60))
            cv.rect(mid-16, ground_y-18, 32, 14, WHITE); cv.text(mid-13, ground_y-15, "41C", RED, 1)
        elif kind == "ice":
            cv.rect(x, y, w, h, (30, 50, 90))
            cv.poly([(x+10, ground_y), (mid-20, y+30), (mid+26, y+42), (x+w-12, ground_y)], (220, 240, 250))
            cv.circle(x+30, y+18, 4, WHITE); cv.circle(x+w-34, y+14, 3, WHITE)
            person(cv, mid+30, ground_y-24, RED)
            cv.circle(mid-34, ground_y-10, 8, INK); cv.circle(mid-34, ground_y-20, 5, INK)
        elif kind == "galaxy":
            cv.rect(x, y, w, h, (16, 20, 44))
            for i in range(28):
                sx = x + (i*37+seed*13) % max(10, w-8); sy = y + (i*23+seed*7) % max(10, h-16)
                cv.rect(sx, sy, 3, 3, WHITE)
            cv.circle(mid, y+h//2, 16, (240, 220, 160))
            cv.line(mid-44, y+h//2+14, mid+44, y+h//2-14, (170, 190, 240), 4)
            cv.circle(mid+34, y+22, 7, INK); cv.circle(mid+34, y+22, 9, GOLD, False)
        else:
            cv.rect(x, y, w, h, (24, 34, 70))
            cv.rect(mid-14, y+26, 28, 18, GOLD)
            cv.poly([(mid-52, y+22), (mid-16, y+30), (mid-16, y+40), (mid-52, y+48)], BLUE)
            cv.poly([(mid+16, y+30), (mid+52, y+22), (mid+52, y+48), (mid+16, y+40)], BLUE)
            cv.line(mid, y+44, mid-24, ground_y, RED, 3)
            cv.circle(mid-30, ground_y-4, 10, (120, 200, 240))
            cv.circle(x+24, y+16, 3, WHITE); cv.circle(x+w-24, y+52, 3, WHITE)
    elif kind in ("coin", "chart", "chip", "money"):
        cv.rect(x+12, y+12, w-24, h-26, WHITE); cv.frame(x+12, y+12, w-24, h-26, INK, 2)
        pts = [(x+22, y+24), (x+w//3, y+34), (mid, y+28), (x+2*w//3, y+h-34), (x+w-24, y+h-24)]
        for i in range(len(pts)-1):
            cv.line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], RED, 4)
        if kind == "coin":
            cv.circle(mid, y+30, 16, GOLD); cv.center(mid, y+26, "B", INK, 2)
        elif kind == "chip":
            cv.rect(mid-18, y+20, 36, 30, INK)
            for px in range(mid-14, mid+16, 9):
                cv.line(px, y+12, px, y+20, GOLD, 3); cv.line(px, y+50, px, y+58, GOLD, 3)
            cv.center(mid, y+30, "AI", WHITE, 1)
        elif kind == "money":
            cv.rect(mid-30, y+18, 60, 30, (150, 205, 150)); cv.frame(mid-30, y+18, 60, 30, GREEN, 2)
            cv.circle(mid, y+33, 11, WHITE); cv.center(mid, y+30, "$", GREEN, 1)
        else:
            for i, bh in enumerate([18, 30, 22, 12]):
                cv.rect(x+26+i*22, ground_y-bh, 14, bh, BLUE if i < 3 else RED)
    elif kind in ("train", "flags", "protest", "tents", "virus", "cheetah", "music", "chess"):
        if kind == "train":
            cv.line(x+8, ground_y-4, x+w-8, ground_y-4, INK, 3)
            for tx in range(x+14, x+w-14, 18):
                cv.line(tx, ground_y-9, tx, ground_y+1, BROWN, 3)
            cv.rect(x+18, ground_y-36, w-52, 28, accent)
            for wx in range(x+26, x+w-44, 18):
                cv.rect(wx, ground_y-30, 11, 11, (255, 240, 180))
            cv.poly([(x+w-34, ground_y-36), (x+w-14, ground_y-22), (x+w-14, ground_y-8), (x+w-34, ground_y-8)], INK)
            cv.circle(x+34, ground_y-4, 6, INK); cv.circle(x+w-40, ground_y-4, 6, INK)
            cv.circle(x+30, y+18, 8, WHITE)
        elif kind == "flags":
            building(cv, mid-30, ground_y-40, 60, 40, (225, 218, 200), accent)
            for i, fc in enumerate([RED, BLUE, GREEN, GOLD]):
                fx = x+22+i*((w-44)//3)
                cv.line(fx, ground_y, fx, y+16, INK, 2)
                cv.poly([(fx, y+16), (fx+20, y+21), (fx, y+27)], fc)
            person(cv, mid-18, ground_y-20, BLUE); person(cv, mid+18, ground_y-20, RED)
        elif kind == "protest":
            building(cv, x+w-54, ground_y-44, 40, 44, (215, 210, 198), accent)
            cv.poly([(x+22, ground_y), (x+36, y+24), (x+50, ground_y)], (232, 110, 30))
            step = 34 if w > 200 else 22
            for i, pc in enumerate([RED, BLUE, GREEN, GOLD, PURPLE]):
                person(cv, x+40+i*step, ground_y-30 if w > 200 else ground_y-22, pc, 2 if w > 200 else 1)
            cv.rect(x+44, y+16, 52, 16, WHITE); cv.frame(x+44, y+16, 52, 16, INK, 2)
            cv.text(x+52, y+20, "STOP!", RED, 1)
            cv.line(mid, y+32, mid, ground_y-24, INK, 2)
        elif kind == "tents":
            cv.circle(mid-18, y+18, 14, (150, 160, 175)); cv.circle(mid+16, y+16, 12, (150, 160, 175))
            for rx in range(x+16, x+w-12, 18):
                cv.line(rx, y+34, rx-5, y+50, BLUE, 3)
            for tx in (x+18, mid-24, x+w-62):
                cv.poly([(tx, ground_y), (tx+22, ground_y-30), (tx+44, ground_y)], SAND)
                cv.poly([(tx+16, ground_y), (tx+22, ground_y-16), (tx+28, ground_y)], BROWN)
            cv.rect(x, ground_y-4, w, 18, (80, 140, 195))
        elif kind == "virus":
            building(cv, x+14, ground_y-48, 52, 48, WHITE, RED)
            cv.rect(x+34, ground_y-42, 12, 30, RED); cv.rect(x+25, ground_y-33, 30, 12, RED)
            cv.circle(mid+30, y+34, 17, GREEN)
            for dx, dy in [(-22,0),(22,0),(0,-22),(0,22),(-16,-16),(16,16)]:
                cv.line(mid+30, y+34, mid+30+dx, y+34+dy, GREEN, 3)
                cv.circle(mid+30+dx, y+34+dy, 4, GREEN)
            person(cv, x+w-24, ground_y-22, BLUE)
        elif kind == "cheetah":
            cv.poly([(x+12, ground_y), (x+34, ground_y-34), (x+56, ground_y)], GREEN)
            cv.poly([(x+w-56, ground_y), (x+w-34, ground_y-30), (x+w-12, ground_y)], GREEN)
            cv.rect(mid-34, ground_y-30, 58, 20, (232, 180, 90))
            cv.circle(mid+32, ground_y-32, 11, (232, 180, 90))
            cv.circle(mid+36, ground_y-35, 2, INK)
            for lx in (mid-28, mid-12, mid+8, mid+20):
                cv.line(lx, ground_y-10, lx-3, ground_y+4, (200, 150, 70), 4)
            cv.line(mid-34, ground_y-28, mid-50, ground_y-44, (200, 150, 70), 4)
            for sx, sy in [(mid-20, ground_y-24), (mid-2, ground_y-18), (mid+12, ground_y-26)]:
                cv.circle(sx, sy, 3, BROWN)
            cv.circle(mid-44, ground_y-12, 8, (232, 180, 90)); cv.circle(mid+44, ground_y-10, 7, (232, 180, 90))
        elif kind == "music":
            cv.rect(mid-6, y+16, 12, 30, INK); cv.circle(mid, y+14, 11, GREY)
            cv.line(mid, y+46, mid, ground_y, INK, 3)
            cv.circle(mid-30, y+34, 10, GOLD); cv.text(mid-34, y+28, "B", INK, 1)
            for nx, ny in [(mid+26, y+24), (mid+40, y+42)]:
                cv.circle(nx, ny, 6, RED); cv.line(nx+6, ny, nx+6, ny-18, RED, 3)
            person(cv, x+28, ground_y-22, PURPLE)
        else:
            for r in range(4):
                for c in range(6):
                    cv.rect(mid-42+c*14, ground_y-56+r*14, 14, 14, WHITE if (r+c) % 2 == 0 else INK)
            cv.frame(mid-42, ground_y-56, 84, 56, BROWN, 3)
            cv.circle(mid-20, ground_y-42, 7, GOLD); cv.circle(mid+18, ground_y-24, 7, GREY)
    else:
        building(cv, mid-30, ground_y-44, 60, 44, WHITE, accent)
        person(cv, mid-40, ground_y-22, accent); person(cv, mid+40, ground_y-22, BLUE)

# Simplified continent silhouettes in lon/lat.
CONTINENTS = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,73),(-75,62),(-65,60),(-55,52),(-65,44),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,16),(-83,9),(-79,9),(-83,15),(-88,14),(-92,15),(-97,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,42),(-124,48),(-130,55),(-145,60),(-158,58),(-165,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-21),(-48,-26),(-52,-33),(-58,-39),(-62,-41),(-65,-45),(-68,-50),(-68,-55),(-71,-54),(-73,-46),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-80,-4),(-77,4)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(30,31),(34,28),(38,22),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(38,-18),(35,-24),(32,-29),(26,-34),(19,-35),(17,-29),(14,-22),(12,-15),(13,-5),(9,4),(4,6),(-4,5),(-13,8),(-17,15)],
 [(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,66),(30,70),(40,68),(50,69),(60,70),(75,72),(90,75),(105,77),(120,73),(135,72),(150,70),(165,69),(178,66),(170,60),(158,52),(142,50),(140,40),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,6),(100,6),(98,10),(94,17),(91,22),(88,22),(86,20),(80,15),(77,8),(73,18),(68,23),(61,25),(57,27),(52,26),(50,29),(48,30),(43,12),(39,21),(35,29),(36,36),(30,36),(27,37),(22,37),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-9,37),(-9,43)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(151,-20),(146,-19),(143,-15),(142,-11),(137,-12),(136,-15),(132,-11),(126,-14),(122,-17),(118,-20),(113,-22)],
 [(167,-45),(172,-41),(174,-37),(178,-38),(176,-40),(174,-42),(169,-46),(167,-45)],
]

def draw_map(cv, x, y, w, h):
    cv.rect(x, y, w, h, (196, 224, 240)); cv.frame(x, y, w, h, INK, 2)
    def proj(lon, lat):
        return (x + int((lon+180)/360*w), y + int((82-lat)/140*h))
    for cont in CONTINENTS:
        cv.poly([proj(lon, lat) for lon, lat in cont], (232, 222, 188))
        pts = [proj(lon, lat) for lon, lat in cont]
        for i in range(len(pts)):
            cv.line(pts[i][0], pts[i][1], pts[(i+1) % len(pts)][0], pts[(i+1) % len(pts)][1], (150, 140, 110), 1)
    cv.rect(x+8, y+h-18, 190, 12, WHITE)
    cv.text(x+12, y+h-15, "PINS 1-30 = ILLUSTRATED CARDS", INK, 1)
    # Antarctica strip
    cv.rect(x+30, y+h-34, w-60, 8, WHITE)
    offsets = {9:(-14,-6),14:(2,-16),18:(16,-8),22:(-4,12),13:(-16,8),5:(14,10),24:(-12,10),29:(12,8),25:(-14,12),27:(14,12),12:(14,-10),7:(16,6),30:(0,-4),19:(0,0),3:(0,0)}
    for s in STORIES[:30]:
        px, py = proj(s[7], s[8])
        dx, dy = offsets.get(s[0], (0, 0)); px += dx; py += dy
        px = min(max(px, x+11), x+w-11); py = min(max(py, y+11), y+h-24)
        cv.circle(px, py, 10, WHITE); cv.circle(px, py, 10, RED, False); cv.circle(px, py, 9, RED, False)
        cv.center(px, py-3, str(s[0]), RED, 1)

def card(cv, x, y, w, h, s, lead=False):
    n, region, field, datelabel, headline, summary, kind = s[0], s[1], s[2], s[3], s[4], s[5], s[6]
    accent = REGION_COLORS[region]
    cv.rect(x, y, w, h, WHITE); cv.frame(x, y, w, h, INK, 2)
    cv.rect(x, y, w, 16, accent)
    cv.text(x+5, y+4, f"{n} {region}/{field}", WHITE, 1)
    img_h = 72 if lead else 46
    scene(cv, x+4, y+19, w-8, img_h, kind, accent, n)
    cv.rect(x+w-40, y+21, 36, 12, WHITE); cv.frame(x+w-40, y+21, 36, 12, INK, 1)
    cv.center(x+w-22, y+23, datelabel, RED, 1)
    ty = y + 22 + img_h
    if lead:
        for ln in wrap(headline, 24)[:2]:
            cv.text(x+7, ty, ln, INK, 2); ty += 17
        for ln in wrap(summary, 48)[:2]:
            cv.text(x+7, ty, ln, (60, 60, 66), 1); ty += 10
    else:
        for ln in wrap(headline, 21)[:3]:
            cv.text(x+6, ty, ln, INK, 1); ty += 10

def main():
    cv = Canvas()
    # Header
    cv.rect(12, 10, 1000, 84, INK)
    cv.center(512, 18, "WORLD IN ONE PAGE", WHITE, 5)
    cv.rect(12, 62, 1000, 32, RED)
    cv.center(512, 68, "SATURDAY 5 DECEMBER 2026  -  45 STORIES  -  11 REGIONS  -  20 FIELDS", WHITE, 2)
    # Leads
    for i, s in enumerate(STORIES[:3]):
        card(cv, 12+i*337, 100, 326, 164, s, lead=True)
    # Map + date check
    draw_map(cv, 12, 270, 640, 140)
    cv.rect(660, 270, 352, 140, WHITE); cv.frame(660, 270, 352, 140, RED, 3)
    cv.rect(660, 270, 352, 20, RED)
    cv.text(668, 276, "DATE CHECK - READ THIS FIRST", WHITE, 1)
    lines = [
        "5 DEC = FIRST REPORTED SAT MORNING",
        "ASIA-PACIFIC / EUROPE EARLY HOURS.",
        "4 DEC = FRIDAY ELSEWHERE, INCL.",
        "AMERICAS EVENING, IN SAT PAPERS.",
        "NO SATURDAY RESULTS INVENTED:",
        "GAMBIA VOTES TODAY; FORT HOOD",
        "EXECUTION SET FOR SATURDAY.",
        "EACH CARD SHOWS ITS DATE LABEL.",
    ]
    ty = 297
    for ln in lines:
        cv.text(670, ty, ln, INK, 1); ty += 13
    # Grid 27 cards + index, 7 cols x 4 rows
    gx, gy, gw, gh, gap = 12, 416, 138, 104, 5
    for i, s in enumerate(STORIES[3:30]):
        card(cv, gx+(i % 7)*(gw+gap), gy+(i//7)*(gh+gap), gw, gh, s)
    ix = gx+6*(gw+gap); iy = gy+3*(gh+gap)
    cv.rect(ix, iy, gw, gh, (255, 248, 220)); cv.frame(ix, iy, gw, gh, GOLD, 2)
    cv.text(ix+6, iy+6, "FIELD INDEX", RED, 1)
    fields = ["POLITICS WAR","DIPLOMACY ECONOMY","MARKETS CLIMATE","WEATHER HEALTH","SCIENCE SPACE","TECH AI ENERGY","TRANSPORT CRIME","COURTS CULTURE","SPORT FOOD","MIGRATION"]
    ty = iy+20
    for f in fields:
        cv.text(ix+6, ty, f, INK, 1); ty += 9
    # ALSO ON
    ay = 856
    cv.rect(12, ay, 1000, 156, WHITE); cv.frame(12, ay, 1000, 156, INK, 2)
    cv.rect(12, ay, 1000, 18, BLUE)
    cv.text(20, ay+5, "ALSO ON - 15 MORE VERIFIED BRIEFS (31-45)", WHITE, 1)
    cv.text(1012-8-cv.text_w("WORLD SOIL + VOLUNTEER DAY"), ay+5, "WORLD SOIL + VOLUNTEER DAY", WHITE, 1)
    for i, s in enumerate(STORIES[30:]):
        col, row = i % 3, i // 3
        bx = 20 + col*334; by = ay+24 + row*26
        accent = REGION_COLORS[s[1]]
        cv.circle(bx+9, by+8, 9, accent)
        cv.center(bx+9, by+5, str(s[0]), WHITE, 1)
        cv.text(bx+23, by, f"{s[1]}/{s[2]} {s[3]}", accent, 1)
        for j, ln in enumerate(wrap(s[4], 46)[:2]):
            cv.text(bx+23, by+10+j*9, ln, INK, 1)
    # PNG encode
    raw = b"".join(b"\x00" + bytes(cv.px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(png)
    regions = {s[1] for s in STORIES}; fields_all = {s[2] for s in STORIES}
    print(f"stories={len(STORIES)} regions={len(regions)} fields={len(fields_all)} bytes={len(png)}")

if __name__ == "__main__":
    main()
