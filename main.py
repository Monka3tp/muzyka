def wczytaj():
    plik = open("Data.txt")
    dane = plik.read()
    lista_danych = dane.split("\n")
    return lista_danych
wczytaj()

class Album:
    def __init__(self, artist, album, songsNumber, year, downloadNumber):
        self.artist = artist
        self.album = album
        self.songsNumber = songsNumber
        self.year = year
        self.downloadNumber = downloadNumber

albumy = []
dane = wczytaj()
while len(dane)>6:
    nowy = Album(dane[0], dane[1], dane[2], dane[3], dane[4])
    albumy.append(nowy)
    dane = dane[6:] #bez pierwszych 6 elem
print(albumy[3].album)
