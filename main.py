"""
Feladat 01
A program eltárolja az "A" vagy "a" betűvel kezdődő szavakat az a_szavak listába.
Ha a lista nem üres kiíratjuk az elemek és a lista eleminek számát.
"""
szavak = ['alma', 'barack', 'Attila', 'kávé', 'szekrény', 'asztal']

a_szavak = [szo for szo in szavak if szo[0].lower() == 'a']
if a_szavak:
  print(f'A listában {len(a_szavak)} db. "A" vagy "a" betűvel kezdődő szó van.')
  print(*a_szavak, sep=', ', end='\n\n')

"""
A program eltárolja az "E" vagy "e" betűket tartalmazó szavakat egy szótárban
Ha a lista nem üres kiíratjuk az elemek és a lista eleminek számát.
Az "E" vagy "e" betűt tartalmazó szavaknál elmentjük, hogy melyik szóban index szerint 
hol, és hány db. e betű található.
"""
szavak2 = ['Elemér', 'Emma', 'ajtó', 'róka', 'egér', 'Ecetera']

e_szavak = {}

for szo in szavak2:
  if 'e' in szo.lower():
      e_szavak[szo] = {'darab': 0, 'index': [] }
      for index, betu in enumerate(szo):
        if betu.lower() == 'e':  
          e_szavak[szo]['darab'] += 1
          e_szavak[szo]['index'].append(index + 1)

for szo, adatok in e_szavak.items():
  index_lista = ','.join(str(x) for x in adatok['index'])
  print(f'A(z) {szo} szó tartalmaz {adatok["darab"]} "e-E" '
        f'betűt (Indexek: {index_lista})')
    

