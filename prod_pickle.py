import os
import pickle

def popola_pickle_panini():
    """
    Crea la cartella 'Dati' (se non esiste) e salva nel file 'prodotti.pickle'
    una lista di panini (prodotti) solo se il file non esiste già.
    
    Ogni prodotto ha i seguenti attributi:
      - id
      - nome
      - descrizione
      - disponibile
      - ingredienti (lista di dizionari, ciascuno con: id, nome, descrizione, allergeni, quantita)
      - prezzo
      - quantita
      - modificato
    """
    if not os.path.exists("Dati"):
        os.makedirs("Dati")

    filepath = os.path.join("Dati", "prodotti.pickle")
    if os.path.exists(filepath):
        print("Il file pickle 'prodotti.pickle' esiste già.")
        return

    # Mappa degli ingredienti master (solo quelli usati nei panini)
    ingredienti_master = {
        1: {"id": 1, "nome": "Pane tipo ciabatta", "descrizione": "Pane artigianale di ciabatta, venduto a pezzi.", "allergeni": "glutine", "quantita": 50},
        2: {"id": 2, "nome": "Hamburger di manzo", "descrizione": "Hamburger di manzo di alta qualità.", "allergeni": "", "quantita": 1000},
        3: {"id": 3, "nome": "Cheddar fuso", "descrizione": "Formaggio cheddar fuso.", "allergeni": "latte", "quantita": 300},
        4: {"id": 4, "nome": "Lattuga", "descrizione": "Foglie di lattuga fresca.", "allergeni": "", "quantita": 200},
        5: {"id": 5, "nome": "Pomodoro", "descrizione": "Pomodoro fresco.", "allergeni": "", "quantita": 150},
        6: {"id": 6, "nome": "Cipolla rossa", "descrizione": "Cipolla rossa, croccante e dal gusto dolce.", "allergeni": "", "quantita": 100},
        7: {"id": 7, "nome": "Maionese", "descrizione": "Maionese tradizionale.", "allergeni": "uova", "quantita": 250},
        8: {"id": 8, "nome": "Ketchup", "descrizione": "Salsa ketchup a base di pomodoro.", "allergeni": "", "quantita": 300},
        9: {"id": 9, "nome": "Pane al sesamo", "descrizione": "Pane arricchito con semi di sesamo.", "allergeni": "glutine, sesamo", "quantita": 50},
        10: {"id": 10, "nome": "Petto di pollo grigliato", "descrizione": "Petto di pollo grigliato, tagliato a fette.", "allergeni": "", "quantita": 800},
        11: {"id": 11, "nome": "Provola affumicata", "descrizione": "Formaggio provola con affumicatura.", "allergeni": "latte", "quantita": 300},
        12: {"id": 12, "nome": "Bacon croccante", "descrizione": "Bacon affumicato e croccante.", "allergeni": "", "quantita": 200},
        13: {"id": 13, "nome": "Insalata iceberg", "descrizione": "Insalata iceberg fresca e croccante.", "allergeni": "", "quantita": 150},
        14: {"id": 14, "nome": "Salsa Caesar", "descrizione": "Salsa Caesar cremosa.", "allergeni": "latte, uova", "quantita": 200},
        15: {"id": 15, "nome": "Pane rustico", "descrizione": "Pane rustico con crosta spessa.", "allergeni": "glutine", "quantita": 40},
        16: {"id": 16, "nome": "Scamorza", "descrizione": "Formaggio scamorza.", "allergeni": "latte", "quantita": 250},
        17: {"id": 17, "nome": "Cipolle caramellate", "descrizione": "Cipolle cotte lentamente fino a caramellizzazione.", "allergeni": "", "quantita": 100},
        18: {"id": 18, "nome": "Jalapeños", "descrizione": "Peperoncini jalapeños freschi.", "allergeni": "", "quantita": 50},
        19: {"id": 19, "nome": "Salsa BBQ", "descrizione": "Salsa barbecue ricca e affumicata.", "allergeni": "", "quantita": 300},
        20: {"id": 20, "nome": "Pane integrale", "descrizione": "Pane integrale, ricco di fibre.", "allergeni": "glutine", "quantita": 50},
        21: {"id": 21, "nome": "Burger di ceci e lenticchie", "descrizione": "Burger vegano a base di ceci e lenticchie.", "allergeni": "", "quantita": 60},
        22: {"id": 22, "nome": "Hummus", "descrizione": "Crema di ceci e tahina.", "allergeni": "sesamo", "quantita": 250},
        23: {"id": 23, "nome": "Zucchine grigliate", "descrizione": "Zucchine fresche grigliate.", "allergeni": "", "quantita": 150},
        24: {"id": 24, "nome": "Pomodori secchi", "descrizione": "Pomodori essiccati al sole.", "allergeni": "", "quantita": 100},
        25: {"id": 25, "nome": "Rucola", "descrizione": "Rucola fresca e pepata.", "allergeni": "", "quantita": 100},
        26: {"id": 26, "nome": "Pane casereccio", "descrizione": "Pane casereccio fatto in casa.", "allergeni": "glutine", "quantita": 40},
        27: {"id": 27, "nome": "Porchetta artigianale", "descrizione": "Porchetta cucinata lentamente con erbe aromatiche.", "allergeni": "", "quantita": 800},
        28: {"id": 28, "nome": "Scaglie di grana", "descrizione": "Grana padano grattugiato a scaglie.", "allergeni": "latte", "quantita": 200},
        29: {"id": 29, "nome": "Crema di carciofi", "descrizione": "Crema a base di carciofi.", "allergeni": "", "quantita": 250},
        30: {"id": 30, "nome": "Olio al tartufo", "descrizione": "Olio extravergine aromatizzato al tartufo.", "allergeni": "", "quantita": 100},
        31: {"id": 31, "nome": "Focaccia morbida", "descrizione": "Focaccia italiana soffice.", "allergeni": "glutine", "quantita": 30},
        32: {"id": 32, "nome": "Prosciutto crudo di Parma", "descrizione": "Prosciutto crudo stagionato di Parma.", "allergeni": "", "quantita": 300},
        33: {"id": 33, "nome": "Burrata", "descrizione": "Burrata fresca e cremosa.", "allergeni": "latte", "quantita": 250},
        34: {"id": 34, "nome": "Pomodorini confit", "descrizione": "Pomodorini cotti lentamente in olio.", "allergeni": "", "quantita": 150},
        35: {"id": 35, "nome": "Basilico", "descrizione": "Basilico fresco.", "allergeni": "", "quantita": 50},
        36: {"id": 36, "nome": "Olio EVO", "descrizione": "Olio extravergine di oliva.", "allergeni": "", "quantita": 500},
        37: {"id": 37, "nome": "Bun morbido", "descrizione": "Panino morbido tipico americano.", "allergeni": "glutine", "quantita": 40},
        38: {"id": 38, "nome": "Pulled pork affumicato", "descrizione": "Carne di maiale sfilacciata e affumicata.", "allergeni": "", "quantita": 700},
        39: {"id": 39, "nome": "Coleslaw", "descrizione": "Insalata di cavolo cremosa.", "allergeni": "", "quantita": 200},
        40: {"id": 40, "nome": "Cetriolini", "descrizione": "Piccoli cetriolini sottaceto.", "allergeni": "", "quantita": 100},
        41: {"id": 41, "nome": "Pane tipo panino messicano", "descrizione": "Pane morbido ideale per panini in stile messicano.", "allergeni": "glutine", "quantita": 50},
        42: {"id": 42, "nome": "Hamburger piccante", "descrizione": "Hamburger insaporito con spezie piccanti.", "allergeni": "", "quantita": 150},
        43: {"id": 43, "nome": "Guacamole", "descrizione": "Crema di avocado con lime e spezie.", "allergeni": "", "quantita": 200},
        44: {"id": 44, "nome": "Pico de gallo", "descrizione": "Salsa fresca a base di pomodoro, cipolla e coriandolo.", "allergeni": "", "quantita": 150},
        45: {"id": 45, "nome": "Salsa chipotle", "descrizione": "Salsa a base di peperoncino chipotle.", "allergeni": "", "quantita": 200},
        46: {"id": 46, "nome": "Pane nero al carbone", "descrizione": "Pane nero arricchito con carbone attivo.", "allergeni": "glutine", "quantita": 40},
        47: {"id": 47, "nome": "Crema di tartufo", "descrizione": "Crema aromatizzata al tartufo.", "allergeni": "", "quantita": 150},
        48: {"id": 48, "nome": "Funghi porcini", "descrizione": "Funghi porcini, freschi o secchi.", "allergeni": "", "quantita": 300},
        49: {"id": 49, "nome": "Scamorza affumicata", "descrizione": "Versione affumicata della scamorza.", "allergeni": "latte", "quantita": 250},
        50: {"id": 50, "nome": "Pane ai cereali", "descrizione": "Pane ricco di cereali integrali.", "allergeni": "glutine", "quantita": 50},
        51: {"id": 51, "nome": "Speck dell’Alto Adige", "descrizione": "Salume affumicato tipico dell’Alto Adige.", "allergeni": "", "quantita": 200},
        52: {"id": 52, "nome": "Brie fuso", "descrizione": "Formaggio Brie fuso.", "allergeni": "latte", "quantita": 250},
        53: {"id": 53, "nome": "Miele", "descrizione": "Miele naturale.", "allergeni": "", "quantita": 100},
        54: {"id": 54, "nome": "Noci tritate", "descrizione": "Noci tritate finemente.", "allergeni": "noci", "quantita": 150},
        55: {"id": 55, "nome": "Pane pugliese", "descrizione": "Pane tipico della tradizione pugliese.", "allergeni": "glutine", "quantita": 40},
        56: {"id": 56, "nome": "Salsiccia sbriciolata", "descrizione": "Salsiccia cotta e sbriciolata.", "allergeni": "", "quantita": 300},
        57: {"id": 57, "nome": "Friarielli", "descrizione": "Verdura tipica napoletana, i friarielli.", "allergeni": "", "quantita": 150},
        58: {"id": 58, "nome": "Peperoncino", "descrizione": "Peperoncino fresco o essiccato.", "allergeni": "", "quantita": 50},
        59: {"id": 59, "nome": "Bagel al sesamo", "descrizione": "Bagel morbido arricchito con semi di sesamo.", "allergeni": "glutine, sesamo", "quantita": 30},
        60: {"id": 60, "nome": "Salmone affumicato", "descrizione": "Salmone affumicato di alta qualità.", "allergeni": "pesce", "quantita": 250},
        61: {"id": 61, "nome": "Formaggio spalmabile", "descrizione": "Formaggio cremoso spalmabile.", "allergeni": "latte", "quantita": 200},
        62: {"id": 62, "nome": "Limone", "descrizione": "Limone fresco.", "allergeni": "", "quantita": 100},
        63: {"id": 63, "nome": "Erba cipollina", "descrizione": "Erba cipollina fresca.", "allergeni": "", "quantita": 50},
        64: {"id": 64, "nome": "Bun al burro", "descrizione": "Panino morbido preparato con burro.", "allergeni": "glutine, latte", "quantita": 40},
        65: {"id": 65, "nome": "Uovo fritto", "descrizione": "Uovo fritto, cucinato a perfezione.", "allergeni": "uova", "quantita": 30},
        66: {"id": 66, "nome": "Cipolla croccante", "descrizione": "Cipolla fritta fino a diventare croccante.", "allergeni": "", "quantita": 100},
        67: {"id": 67, "nome": "Salsa speciale", "descrizione": "Salsa segreta con un mix di ingredienti.", "allergeni": "", "quantita": 150},
        68: {"id": 68, "nome": "Pane focaccia", "descrizione": "Focaccia italiana spessa e soffice.", "allergeni": "glutine", "quantita": 40},
        69: {"id": 69, "nome": "Mozzarella di bufala", "descrizione": "Mozzarella di bufala fresca.", "allergeni": "latte", "quantita": 300},
        70: {"id": 70, "nome": "Pomodoro cuore di bue", "descrizione": "Varietà di pomodoro succoso e particolare.", "allergeni": "", "quantita": 150},
        71: {"id": 71, "nome": "Pesto di basilico", "descrizione": "Salsa al basilico e pinoli.", "allergeni": "frutta a guscio", "quantita": 100},
        72: {"id": 72, "nome": "Origano fresco", "descrizione": "Origano fresco appena raccolto.", "allergeni": "", "quantita": 30},
        73: {"id": 73, "nome": "Pane pizza", "descrizione": "Impasto per pizza, cotto in forno.", "allergeni": "glutine", "quantita": 50},
        74: {"id": 74, "nome": "Salamino piccante", "descrizione": "Salame piccante, tagliato a fette.", "allergeni": "", "quantita": 200},
        75: {"id": 75, "nome": "Provola", "descrizione": "Formaggio provola non affumicato.", "allergeni": "latte", "quantita": 250},
        76: {"id": 76, "nome": "Peperoni grigliati", "descrizione": "Peperoni grigliati, dolci e leggermente affumicati.", "allergeni": "", "quantita": 150},
        77: {"id": 77, "nome": "Salsa piccante", "descrizione": "Salsa con un tocco piccante.", "allergeni": "", "quantita": 150}
    }

    # Lista dei panini (prodotti)
    panini = [
        {
            "id": 1,
            "nome": "Il Classicone",
            "descrizione": "Panino classico con hamburger di manzo, cheddar, lattuga, pomodoro, cipolla rossa, maionese e ketchup.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[1],
                ingredienti_master[2],
                ingredienti_master[3],
                ingredienti_master[4],
                ingredienti_master[5],
                ingredienti_master[6],
                ingredienti_master[7],
                ingredienti_master[8]
            ],
            "prezzo": 7.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 2,
            "nome": "Chicken Chup",
            "descrizione": "Panino con petto di pollo grigliato, provola affumicata, bacon croccante, insalata iceberg e salsa Caesar.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[9],
                ingredienti_master[10],
                ingredienti_master[11],
                ingredienti_master[12],
                ingredienti_master[13],
                ingredienti_master[14]
            ],
            "prezzo": 8.00,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 3,
            "nome": "Spaccabudella",
            "descrizione": "Panino robusto con doppio hamburger, scamorza, cipolle caramellate, jalapeños, salsa BBQ e lattuga.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[15],
                ingredienti_master[2],
                ingredienti_master[2],  # doppio hamburger
                ingredienti_master[16],
                ingredienti_master[17],
                ingredienti_master[18],
                ingredienti_master[19],
                ingredienti_master[4]
            ],
            "prezzo": 9.00,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 4,
            "nome": "Veggy Bomb",
            "descrizione": "Panino vegano con burger di ceci e lenticchie, hummus, zucchine grigliate, pomodori secchi e rucola.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[20],
                ingredienti_master[21],
                ingredienti_master[22],
                ingredienti_master[23],
                ingredienti_master[24],
                ingredienti_master[25]
            ],
            "prezzo": 8.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 5,
            "nome": "Porchettoso",
            "descrizione": "Panino con porchetta artigianale, pane casereccio, scaglie di grana, crema di carciofi, rucola e olio al tartufo.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[26],
                ingredienti_master[27],
                ingredienti_master[28],
                ingredienti_master[29],
                ingredienti_master[25],
                ingredienti_master[30]
            ],
            "prezzo": 10.00,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 6,
            "nome": "Crudo Supreme",
            "descrizione": "Panino con prosciutto crudo di Parma, focaccia morbida, burrata, pomodorini confit, basilico e olio EVO.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[31],
                ingredienti_master[32],
                ingredienti_master[33],
                ingredienti_master[34],
                ingredienti_master[35],
                ingredienti_master[36]
            ],
            "prezzo": 11.00,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 7,
            "nome": "Pulled Porky",
            "descrizione": "Panino con pulled pork affumicato, bun morbido, coleslaw, salsa BBQ e cetriolini.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[37],
                ingredienti_master[38],
                ingredienti_master[39],
                ingredienti_master[19],
                ingredienti_master[40]
            ],
            "prezzo": 9.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 8,
            "nome": "Mexican Vibes",
            "descrizione": "Panino con hamburger piccante, pane tipo panino messicano, guacamole, pico de gallo, jalapeños e salsa chipotle.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[41],
                ingredienti_master[42],
                ingredienti_master[43],
                ingredienti_master[44],
                ingredienti_master[18],
                ingredienti_master[45]
            ],
            "prezzo": 9.00,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 9,
            "nome": "Truffle King",
            "descrizione": "Panino con hamburger di manzo, pane nero al carbone, crema di tartufo, funghi porcini, scamorza affumicata e rucola.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[46],
                ingredienti_master[2],
                ingredienti_master[47],
                ingredienti_master[48],
                ingredienti_master[49],
                ingredienti_master[25]
            ],
            "prezzo": 12.00,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 10,
            "nome": "Brie & Speck",
            "descrizione": "Panino con pane ai cereali, speck dell’Alto Adige, brie fuso, miele, noci tritate e rucola.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[50],
                ingredienti_master[51],
                ingredienti_master[52],
                ingredienti_master[53],
                ingredienti_master[54],
                ingredienti_master[25]
            ],
            "prezzo": 11.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 11,
            "nome": "La Bomba",
            "descrizione": "Panino con pane pugliese, salsiccia sbriciolata, friarielli, provola affumicata e peperoncino.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[55],
                ingredienti_master[56],
                ingredienti_master[57],
                ingredienti_master[11],
                ingredienti_master[58]
            ],
            "prezzo": 8.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 12,
            "nome": "Salmon Chill",
            "descrizione": "Panino con bagel al sesamo, salmone affumicato, formaggio spalmabile, rucola, limone ed erba cipollina.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[59],
                ingredienti_master[60],
                ingredienti_master[61],
                ingredienti_master[25],
                ingredienti_master[62],
                ingredienti_master[63]
            ],
            "prezzo": 10.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 13,
            "nome": "American Dream",
            "descrizione": "Panino con bun al burro, hamburger 200g, cheddar doppio, bacon, uovo fritto, cipolla croccante e salsa speciale.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[64],
                ingredienti_master[2],
                ingredienti_master[3],
                ingredienti_master[3],  # cheddar doppio
                ingredienti_master[12],
                ingredienti_master[65],
                ingredienti_master[66],
                ingredienti_master[67]
            ],
            "prezzo": 12.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 14,
            "nome": "Caprese 2.0",
            "descrizione": "Panino con pane focaccia, mozzarella di bufala, pomodoro cuore di bue, pesto di basilico, origano fresco e olio EVO.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[68],
                ingredienti_master[69],
                ingredienti_master[70],
                ingredienti_master[71],
                ingredienti_master[72],
                ingredienti_master[36]
            ],
            "prezzo": 9.50,
            "quantita": 10,
            "modificato": False
        },
        {
            "id": 15,
            "nome": "Zingaro",
            "descrizione": "Panino con pane pizza, salamino piccante, provola, peperoni grigliati, salsa piccante e cipolla rossa.",
            "disponibile": True,
            "ingredienti": [
                ingredienti_master[73],
                ingredienti_master[74],
                ingredienti_master[75],
                ingredienti_master[76],
                ingredienti_master[77],
                ingredienti_master[6]
            ],
            "prezzo": 8.00,
            "quantita": 10,
            "modificato": False
        }
    ]

    try:
        with open(filepath, "wb") as f:
            pickle.dump(panini, f)
        print("File pickle 'prodotti.pickle' popolato con i panini.")
    except Exception as e:
        print("Errore durante il popolamento del pickle:", e)

if __name__ == "__main__":
    popola_pickle_panini()
