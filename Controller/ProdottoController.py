from PyQt6.QtWidgets import QMessageBox

from Model.ingrediente import Ingrediente
from Model.prodotto import Prodotto

class ProdottoController:
    def __init__(self):
        pass

    def refresh_disponibilita(self):
        """
        Rilegge tutti i prodotti dal pickle, aggiorna 'disponibile'
        in base allo stock degli ingredienti e riscrive il pickle solo se serve.
        """
        ingr_model = Ingrediente()
        prod_model = Prodotto()

        lista = prod_model._load()

        changed = False
        for p in lista:
            ids = [i["id"] for i in p.get("ingredienti", [])]
            ok = all(ingr_model.get_quantita(iid) > 0 for iid in ids)
            if p.get("disponibile") != ok:
                p["disponibile"] = ok
                changed = True

        if changed:
            prod_model._save(lista)


    def aggiungi_prodotto(self, nome, descrizione, disponibile, ingredienti, prezzo):
        self.refresh_disponibilita()

        # Verifica se esiste già un prodotto con lo stesso nome (case insensitive)
        prodotti = Prodotto().leggi_tutti_i_prodotti()
        if any(p["nome"].lower() == nome.lower() for p in prodotti):
            QMessageBox.critical(None, "Errore", f"Esiste già un prodotto chiamato '{nome}'")
            return False

        nuovo = Prodotto()
        nuovo.aggiungi_prodotto(nome, descrizione, disponibile, ingredienti, prezzo)
        print(f"Prodotto '{nome}' aggiunto correttamente.")

        self.refresh_disponibilita()
        return True

    def aggiorna_prodotto(self, id, nome=None, descrizione=None, disponibile=None, ingredienti=None, prezzo=None):
        self.refresh_disponibilita()

        modello = Prodotto()
        modello.id = id
        modello.aggiorna_prodotto(nome, descrizione, disponibile, ingredienti, prezzo)
        print(f"Prodotto con id {id} aggiornato.")

        # e dopo
        self.refresh_disponibilita()
        return True


    def rimuovi_prodotto(self, id):
        modello = Prodotto()
        prod = modello.ricerca_prodotto_id(id)
        if prod is None:
            print(f"Prodotto con id {id} non trovato!")
            return False

        prod.rimuovi_prodotto()
        print(f"Prodotto con id {id} rimosso.")
        return True

    def ricerca_prodotto_nome(self, nome):
        """
        Restituisce una lista di prodotti in cui il nome contiene (case-insensitive)
        la stringa di ricerca passata come parametro.
        """
        modello = Prodotto()
        prodotti = modello.leggi_tutti_i_prodotti()
        return [prod for prod in prodotti if nome.lower() in prod["nome"].lower()]


    def visualizza_tutti(self):
        modello = Prodotto()
        lista = modello.leggi_tutti_i_prodotti()
        if lista:
            print("Lista dei prodotti:")
            for prod in lista:
                print(prod)
        else:
            print("Nessun prodotto trovato.")
