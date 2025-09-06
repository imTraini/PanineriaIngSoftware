import os
import pickle

def popola_pickle_ingredienti():
    """
    Crea la cartella 'Dati' (se non esiste) e salva nel file 'ingredienti.pickle'
    una lista di ingredienti iniziali solo se il file non esiste già.

    Ogni ingrediente è rappresentato da un dizionario con i seguenti attributi:
      - id
      - nome
      - descrizione
      - allergeni (stringa; ad es. "glutine, latte", oppure vuota se non presenti)
      - quantita (quantità in stock, espressa in unità, grammi o ml a seconda dell'ingrediente)
    """
    if not os.path.exists("Dati"):
        os.makedirs("Dati")

    filepath = os.path.join("Dati", "ingredienti.pickle")
    if not os.path.exists(filepath):
        ingredienti_iniziali = [
            {
                "id": 1,
                "nome": "Pane tipo ciabatta",
                "descrizione": "Pane artigianale di ciabatta, venduto a pezzi.",
                "allergeni": "glutine",
                "quantita": 50  # pezzi
            },
            {
                "id": 2,
                "nome": "Hamburger di manzo",
                "descrizione": "Hamburger di manzo di alta qualità.",
                "allergeni": "",
                "quantita": 1000  # grammi disponibili
            },
            {
                "id": 3,
                "nome": "Cheddar fuso",
                "descrizione": "Formaggio cheddar fuso.",
                "allergeni": "latte",
                "quantita": 300  # grammi
            },
            {
                "id": 4,
                "nome": "Lattuga",
                "descrizione": "Foglie di lattuga fresca.",
                "allergeni": "",
                "quantita": 200  # grammi
            },
            {
                "id": 5,
                "nome": "Pomodoro",
                "descrizione": "Pomodoro fresco.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 6,
                "nome": "Cipolla rossa",
                "descrizione": "Cipolla rossa, croccante e dal gusto dolce.",
                "allergeni": "",
                "quantita": 100  # grammi
            },
            {
                "id": 7,
                "nome": "Maionese",
                "descrizione": "Maionese tradizionale.",
                "allergeni": "uova",
                "quantita": 250  # ml/grammi
            },
            {
                "id": 8,
                "nome": "Ketchup",
                "descrizione": "Salsa ketchup a base di pomodoro.",
                "allergeni": "",
                "quantita": 300  # ml/grammi
            },
            {
                "id": 9,
                "nome": "Pane al sesamo",
                "descrizione": "Pane arricchito con semi di sesamo.",
                "allergeni": "glutine, sesamo",
                "quantita": 50  # pezzi
            },
            {
                "id": 10,
                "nome": "Petto di pollo grigliato",
                "descrizione": "Petto di pollo grigliato, tagliato a fette.",
                "allergeni": "",
                "quantita": 800  # grammi
            },
            {
                "id": 11,
                "nome": "Provola affumicata",
                "descrizione": "Formaggio provola con affumicatura.",
                "allergeni": "latte",
                "quantita": 300  # grammi
            },
            {
                "id": 12,
                "nome": "Bacon croccante",
                "descrizione": "Bacon affumicato e croccante.",
                "allergeni": "",
                "quantita": 200  # grammi
            },
            {
                "id": 13,
                "nome": "Insalata iceberg",
                "descrizione": "Insalata iceberg fresca e croccante.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 14,
                "nome": "Salsa Caesar",
                "descrizione": "Salsa Caesar cremosa.",
                "allergeni": "latte, uova",
                "quantita": 200  # ml
            },
            {
                "id": 15,
                "nome": "Pane rustico",
                "descrizione": "Pane rustico con crosta spessa.",
                "allergeni": "glutine",
                "quantita": 40  # pezzi
            },
            {
                "id": 16,
                "nome": "Scamorza",
                "descrizione": "Formaggio scamorza.",
                "allergeni": "latte",
                "quantita": 250  # grammi
            },
            {
                "id": 17,
                "nome": "Cipolle caramellate",
                "descrizione": "Cipolle cotte lentamente fino a caramellizzazione.",
                "allergeni": "",
                "quantita": 100  # grammi
            },
            {
                "id": 18,
                "nome": "Jalapeños",
                "descrizione": "Peperoncini jalapeños freschi.",
                "allergeni": "",
                "quantita": 50  # grammi
            },
            {
                "id": 19,
                "nome": "Salsa BBQ",
                "descrizione": "Salsa barbecue ricca e affumicata.",
                "allergeni": "",
                "quantita": 300  # ml
            },
            {
                "id": 20,
                "nome": "Pane integrale",
                "descrizione": "Pane integrale, ricco di fibre.",
                "allergeni": "glutine",
                "quantita": 50  # pezzi
            },
            {
                "id": 21,
                "nome": "Burger di ceci e lenticchie",
                "descrizione": "Burger vegano a base di ceci e lenticchie.",
                "allergeni": "",
                "quantita": 60  # unità preconfezionate
            },
            {
                "id": 22,
                "nome": "Hummus",
                "descrizione": "Crema di ceci e tahina.",
                "allergeni": "sesamo",
                "quantita": 250  # grammi
            },
            {
                "id": 23,
                "nome": "Zucchine grigliate",
                "descrizione": "Zucchine fresche grigliate.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 24,
                "nome": "Pomodori secchi",
                "descrizione": "Pomodori essiccati al sole.",
                "allergeni": "",
                "quantita": 100  # grammi
            },
            {
                "id": 25,
                "nome": "Rucola",
                "descrizione": "Rucola fresca e pepata.",
                "allergeni": "",
                "quantita": 100  # grammi
            },
            {
                "id": 26,
                "nome": "Pane casereccio",
                "descrizione": "Pane casereccio fatto in casa.",
                "allergeni": "glutine",
                "quantita": 40  # pezzi
            },
            {
                "id": 27,
                "nome": "Porchetta artigianale",
                "descrizione": "Porchetta cucinata lentamente con erbe aromatiche.",
                "allergeni": "",
                "quantita": 800  # grammi
            },
            {
                "id": 28,
                "nome": "Scaglie di grana",
                "descrizione": "Grana padano grattugiato a scaglie.",
                "allergeni": "latte",
                "quantita": 200  # grammi
            },
            {
                "id": 29,
                "nome": "Crema di carciofi",
                "descrizione": "Crema a base di carciofi.",
                "allergeni": "",
                "quantita": 250  # grammi
            },
            {
                "id": 30,
                "nome": "Olio al tartufo",
                "descrizione": "Olio extravergine aromatizzato al tartufo.",
                "allergeni": "",
                "quantita": 100  # ml
            },
            {
                "id": 31,
                "nome": "Focaccia morbida",
                "descrizione": "Focaccia italiana soffice.",
                "allergeni": "glutine",
                "quantita": 30  # pezzi
            },
            {
                "id": 32,
                "nome": "Prosciutto crudo di Parma",
                "descrizione": "Prosciutto crudo stagionato di Parma.",
                "allergeni": "",
                "quantita": 300  # grammi
            },
            {
                "id": 33,
                "nome": "Burrata",
                "descrizione": "Burrata fresca e cremosa.",
                "allergeni": "latte",
                "quantita": 250  # grammi
            },
            {
                "id": 34,
                "nome": "Pomodorini confit",
                "descrizione": "Pomodorini cotti lentamente in olio.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 35,
                "nome": "Basilico",
                "descrizione": "Basilico fresco.",
                "allergeni": "",
                "quantita": 50  # grammi
            },
            {
                "id": 36,
                "nome": "Olio EVO",
                "descrizione": "Olio extravergine di oliva.",
                "allergeni": "",
                "quantita": 500  # ml
            },
            {
                "id": 37,
                "nome": "Bun morbido",
                "descrizione": "Panino morbido tipico americano.",
                "allergeni": "glutine",
                "quantita": 40  # pezzi
            },
            {
                "id": 38,
                "nome": "Pulled pork affumicato",
                "descrizione": "Carne di maiale sfilacciata e affumicata.",
                "allergeni": "",
                "quantita": 700  # grammi
            },
            {
                "id": 39,
                "nome": "Coleslaw",
                "descrizione": "Insalata di cavolo cremosa.",
                "allergeni": "",
                "quantita": 200  # grammi
            },
            {
                "id": 40,
                "nome": "Cetriolini",
                "descrizione": "Piccoli cetriolini sottaceto.",
                "allergeni": "",
                "quantita": 100  # grammi
            },
            {
                "id": 41,
                "nome": "Pane tipo panino messicano",
                "descrizione": "Pane morbido ideale per panini in stile messicano.",
                "allergeni": "glutine",
                "quantita": 50  # pezzi
            },
            {
                "id": 42,
                "nome": "Hamburger piccante",
                "descrizione": "Hamburger insaporito con spezie piccanti.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 43,
                "nome": "Guacamole",
                "descrizione": "Crema di avocado con lime e spezie.",
                "allergeni": "",
                "quantita": 200  # grammi
            },
            {
                "id": 44,
                "nome": "Pico de gallo",
                "descrizione": "Salsa fresca a base di pomodoro, cipolla e coriandolo.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 45,
                "nome": "Salsa chipotle",
                "descrizione": "Salsa a base di peperoncino chipotle.",
                "allergeni": "",
                "quantita": 200  # ml
            },
            {
                "id": 46,
                "nome": "Pane nero al carbone",
                "descrizione": "Pane nero arricchito con carbone attivo.",
                "allergeni": "glutine",
                "quantita": 40  # pezzi
            },
            {
                "id": 47,
                "nome": "Crema di tartufo",
                "descrizione": "Crema aromatizzata al tartufo.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 48,
                "nome": "Funghi porcini",
                "descrizione": "Funghi porcini, freschi o secchi.",
                "allergeni": "",
                "quantita": 300  # grammi
            },
            {
                "id": 49,
                "nome": "Scamorza affumicata",
                "descrizione": "Versione affumicata della scamorza.",
                "allergeni": "latte",
                "quantita": 250  # grammi
            },
            {
                "id": 50,
                "nome": "Pane ai cereali",
                "descrizione": "Pane ricco di cereali integrali.",
                "allergeni": "glutine",
                "quantita": 50  # pezzi
            },
            {
                "id": 51,
                "nome": "Speck dell’Alto Adige",
                "descrizione": "Salume affumicato tipico dell’Alto Adige.",
                "allergeni": "",
                "quantita": 200  # grammi
            },
            {
                "id": 52,
                "nome": "Brie fuso",
                "descrizione": "Formaggio Brie fuso.",
                "allergeni": "latte",
                "quantita": 250  # grammi
            },
            {
                "id": 53,
                "nome": "Miele",
                "descrizione": "Miele naturale.",
                "allergeni": "",
                "quantita": 100  # grammi/ml
            },
            {
                "id": 54,
                "nome": "Noci tritate",
                "descrizione": "Noci tritate finemente.",
                "allergeni": "noci",
                "quantita": 150  # grammi
            },
            {
                "id": 55,
                "nome": "Pane pugliese",
                "descrizione": "Pane tipico della tradizione pugliese.",
                "allergeni": "glutine",
                "quantita": 40  # pezzi
            },
            {
                "id": 56,
                "nome": "Salsiccia sbriciolata",
                "descrizione": "Salsiccia cotta e sbriciolata.",
                "allergeni": "",
                "quantita": 300  # grammi
            },
            {
                "id": 57,
                "nome": "Friarielli",
                "descrizione": "Verdura tipica napoletana, i friarielli.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 58,
                "nome": "Peperoncino",
                "descrizione": "Peperoncino fresco o essiccato.",
                "allergeni": "",
                "quantita": 50  # grammi
            },
            {
                "id": 59,
                "nome": "Bagel al sesamo",
                "descrizione": "Bagel morbido arricchito con semi di sesamo.",
                "allergeni": "glutine, sesamo",
                "quantita": 30  # pezzi
            },
            {
                "id": 60,
                "nome": "Salmone affumicato",
                "descrizione": "Salmone affumicato di alta qualità.",
                "allergeni": "pesce",
                "quantita": 250  # grammi
            },
            {
                "id": 61,
                "nome": "Formaggio spalmabile",
                "descrizione": "Formaggio cremoso spalmabile.",
                "allergeni": "latte",
                "quantita": 200  # grammi
            },
            {
                "id": 62,
                "nome": "Limone",
                "descrizione": "Limone fresco.",
                "allergeni": "",
                "quantita": 100  # grammi (circa 1 limone)
            },
            {
                "id": 63,
                "nome": "Erba cipollina",
                "descrizione": "Erba cipollina fresca.",
                "allergeni": "",
                "quantita": 50  # grammi
            },
            {
                "id": 64,
                "nome": "Bun al burro",
                "descrizione": "Panino morbido preparato con burro.",
                "allergeni": "glutine, latte",
                "quantita": 40  # pezzi
            },
            {
                "id": 65,
                "nome": "Uovo fritto",
                "descrizione": "Uovo fritto, cucinato a perfezione.",
                "allergeni": "uova",
                "quantita": 30  # unità (scorta)
            },
            {
                "id": 66,
                "nome": "Cipolla croccante",
                "descrizione": "Cipolla fritta fino a diventare croccante.",
                "allergeni": "",
                "quantita": 100  # grammi
            },
            {
                "id": 67,
                "nome": "Salsa speciale",
                "descrizione": "Salsa segreta con un mix di ingredienti.",
                "allergeni": "",
                "quantita": 150  # ml
            },
            {
                "id": 68,
                "nome": "Pane focaccia",
                "descrizione": "Focaccia italiana spessa e soffice.",
                "allergeni": "glutine",
                "quantita": 40  # pezzi
            },
            {
                "id": 69,
                "nome": "Mozzarella di bufala",
                "descrizione": "Mozzarella di bufala fresca.",
                "allergeni": "latte",
                "quantita": 300  # grammi
            },
            {
                "id": 70,
                "nome": "Pomodoro cuore di bue",
                "descrizione": "Varietà di pomodoro succoso e particolare.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 71,
                "nome": "Pesto di basilico",
                "descrizione": "Salsa al basilico e pinoli.",
                "allergeni": "frutta a guscio",
                "quantita": 100  # grammi
            },
            {
                "id": 72,
                "nome": "Origano fresco",
                "descrizione": "Origano fresco appena raccolto.",
                "allergeni": "",
                "quantita": 30  # grammi
            },
            {
                "id": 73,
                "nome": "Pane pizza",
                "descrizione": "Impasto per pizza, cotto in forno.",
                "allergeni": "glutine",
                "quantita": 50  # pezzi
            },
            {
                "id": 74,
                "nome": "Salamino piccante",
                "descrizione": "Salame piccante, tagliato a fette.",
                "allergeni": "",
                "quantita": 200  # grammi
            },
            {
                "id": 75,
                "nome": "Provola",
                "descrizione": "Formaggio provola non affumicato.",
                "allergeni": "latte",
                "quantita": 250  # grammi
            },
            {
                "id": 76,
                "nome": "Peperoni grigliati",
                "descrizione": "Peperoni grigliati, dolci e leggermente affumicati.",
                "allergeni": "",
                "quantita": 150  # grammi
            },
            {
                "id": 77,
                "nome": "Salsa piccante",
                "descrizione": "Salsa con un tocco piccante.",
                "allergeni": "",
                "quantita": 150  # ml
            }
        ]

        try:
            with open(filepath, "wb") as f:
                pickle.dump(ingredienti_iniziali, f)
            print("File pickle 'ingredienti.pickle' popolato con gli ingredienti.")
        except Exception as e:
            print("Errore durante il popolamento del pickle:", e)
    else:
        print("Il file pickle 'ingredienti.pickle' esiste già.")

if __name__ == "__main__":
    popola_pickle_ingredienti()
