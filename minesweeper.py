import pygame
import random
import sys

# inicializace pygame
pygame.init()

# velikost hrací plochy
POCET_RADKU = 10
POCET_SLOUPCU = 10
VELIKOST_POLICKA = 40
POCET_MIN = 10

# velikost okna
SIRKA = POCET_SLOUPCU * VELIKOST_POLICKA
VYSKA = POCET_RADKU * VELIKOST_POLICKA
okno = pygame.display.set_mode((SIRKA, VYSKA))
pygame.display.set_caption("Minesweeper")

# barvy
SEDIVA = (200, 200, 200)
TMAVA = (150, 150, 150)
CERNA = (0, 0, 0)
CERVENA = (200, 0, 0)
MODRA = (0, 0, 200)

# font
font = pygame.font.SysFont(None, 30)

# herní pole
pole = []
odkryto = []
vlajky = []

for r in range(POCET_RADKU):
    pole.append([0] * POCET_SLOUPCU)
    odkryto.append([False] * POCET_SLOUPCU)
    vlajky.append([False] * POCET_SLOUPCU)

# rozmístění min
miny = 0
while miny < POCET_MIN:
    r = random.randint(0, POCET_RADKU - 1)
    s = random.randint(0, POCET_SLOUPCU - 1)
    if pole[r][s] != -1:
        pole[r][s] = -1
        miny += 1

# počítání čísel kolem min
for r in range(POCET_RADKU):
    for s in range(POCET_SLOUPCU):
        if pole[r][s] == -1:
            continue
        pocet = 0
        for dr in [-1, 0, 1]:
            for ds in [-1, 0, 1]:
                nr = r + dr
                ns = s + ds
                if 0 <= nr < POCET_RADKU and 0 <= ns < POCET_SLOUPCU:
                    if pole[nr][ns] == -1:
                        pocet += 1
        pole[r][s] = pocet

# funkce na vykreslení
def vykresli():
    okno.fill(CERNA)
    for r in range(POCET_RADKU):
        for s in range(POCET_SLOUPCU):
            x = s * VELIKOST_POLICKA
            y = r * VELIKOST_POLICKA
            rect = pygame.Rect(x, y, VELIKOST_POLICKA, VELIKOST_POLICKA)

            if odkryto[r][s]:
                pygame.draw.rect(okno, SEDIVA, rect)
                if pole[r][s] > 0:
                    text = font.render(str(pole[r][s]), True, MODRA)
                    okno.blit(text, (x + 12, y + 8))
                if pole[r][s] == -1:
                    pygame.draw.circle(okno, CERVENA, rect.center, 10)
            else:
                pygame.draw.rect(okno, TMAVA, rect)
                if vlajky[r][s]:
                    text = font.render("F", True, CERVENA)
                    okno.blit(text, (x + 12, y + 8))

            pygame.draw.rect(okno, CERNA, rect, 1)

    pygame.display.update()

# odkrytí políček (rekurze)
def odkryj_okoli(r, s):
    for dr in [-1, 0, 1]:
        for ds in [-1, 0, 1]:
            nr = r + dr
            ns = s + ds
            if 0 <= nr < POCET_RADKU and 0 <= ns < POCET_SLOUPCU:
                if not odkryto[nr][ns] and not vlajky[nr][ns]:
                    odkryto[nr][ns] = True
                    if pole[nr][ns] == 0:
                        odkryj_okoli(nr, ns)

# hlavní smyčka
hra_bezi = True
while hra_bezi:
    vykresli()
    for udalost in pygame.event.get():
        if udalost.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if udalost.type == pygame.MOUSEBUTTONDOWN:
            mys_x, mys_y = pygame.mouse.get_pos()
            s = mys_x // VELIKOST_POLICKA
            r = mys_y // VELIKOST_POLICKA

            # levé tlačítko
            if udalost.button == 1 and not vlajky[r][s]:
                odkryto[r][s] = True
                if pole[r][s] == -1:
                    print("Prohrál jsi!")
                    hra_bezi = False
                if pole[r][s] == 0:
                    odkryj_okoli(r, s)

            # pravé tlačítko
            if udalost.button == 3 and not odkryto[r][s]:
                vlajky[r][s] = not vlajky[r][s]

pygame.quit()