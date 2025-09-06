import os
from datetime import date
from Model.ordine import Ordine
from Model.ingrediente import Ingrediente
from Model.prodotto import Prodotto
from Controller.ProdottoController import ProdottoController

class OrdineController:
    def __init__(self):
        pass

    def aggiorna_disponibilita_prodotti(self, scaling, ingrediente_model):
        """
        Per ogni ingrediente modificato, controlla la disponibilità dei prodotti che lo contengono.
        """
        prod_model = Prodotto()
        prodotti_salvati = prod_model.leggi_tutti_i_prodotti()
        prod_controller = ProdottoController()

        for prod in prodotti_salvati:
            if any(ing["id"] in scaling for ing in prod.get("ingredienti", [])):
                disponibile = True
                for ing in prod.get("ingredienti", []):
                    if ingrediente_model.get_quantita(ing["id"]) == 0:
                        disponibile = False
                        break
                if prod.get("disponibile") != disponibile:
                    prod_controller.aggiorna_prodotto(prod["id"], disponibile=disponibile)

    def refresh_disponibilita_tutti_prodotti(self):
        """
        Controlla tutti i prodotti e imposta disponibile=False se contengono ingredienti a 0.
        """
        ingrediente_model = Ingrediente()
        prod_model = Prodotto()
        prod_controller = ProdottoController()
        prodotti = prod_model.leggi_tutti_i_prodotti()

        for prod in prodotti:
            ingreds = prod.get("ingredienti", [])
            disponibile = all(ingrediente_model.get_quantita(ing["id"]) > 0 for ing in ingreds)
            if prod.get("disponibile") != disponibile:
                prod_controller.aggiorna_prodotto(prod["id"], disponibile=disponibile)

    def aggiungi_ordine(self, id, data, importo, pagamento, prodotti, stato, tavolo):
        modello = Ordine()
        if modello.ricerca_ordine_id(id) is not None:
            print(f"Ordine con id {id} già esistente!")
            return False

        ingrediente_model = Ingrediente()
        scaling = {}
        for prod in prodotti:
            if not getattr(prod, "modificato", False):
                for ing in prod.ingredienti:
                    ing_id = ing.get("id") if isinstance(ing, dict) else ing.id
                    scaling[ing_id] = scaling.get(ing_id, 0) + prod.quantita
        if scaling:
            ingrediente_model.modifica_disponibilita(scaling)
            self.aggiorna_disponibilita_prodotti(scaling, ingrediente_model)

        nuovo = Ordine(id, data, importo, pagamento, prodotti, stato, tavolo)
        nuovo.aggiungi_ordine(id, data, importo, pagamento, prodotti, stato, tavolo)
        print(f"Ordine con id {id} aggiunto correttamente.")

        self.refresh_disponibilita_tutti_prodotti()
        return True

    def aggiorna_ordine(self, id, data=None, importo=None, pagamento=None, prodotti=None, stato=None, tavolo=None):
        modello = Ordine()
        ord_obj = modello.ricerca_ordine_id(id)
        if ord_obj is None:
            print(f"Ordine con id {id} non trovato!")
            return False

        ingrediente_model = Ingrediente()

        def key_of(p):
            if isinstance(p, dict):
                return (p.get("id"), p.get("modificato", False))
            return (p.id, getattr(p, "modificato", False))

        def qty_of(p):
            return (p.get("quantita", 1) if isinstance(p, dict) else p.quantita)

        old_products = { key_of(p): p for p in ord_obj.prodotti }
        new_list = prodotti if prodotti is not None else ord_obj.prodotti
        new_products = { key_of(p): p for p in new_list }

        scaling = {}

        # 1) Prodotti rimossi: restituisco gli ingredienti
        for key, prod in old_products.items():
            is_mod = (prod.get("modificato", False) if isinstance(prod, dict)
                      else getattr(prod, "modificato", False))
            if key not in new_products and not is_mod:
                for ing in (prod.get("ingredienti", []) if isinstance(prod, dict) else prod.ingredienti):
                    ing_id = ing.get("id") if isinstance(ing, dict) else ing.id
                    scaling[ing_id] = scaling.get(ing_id, 0) - qty_of(prod)

        # 2) Prodotti nuovi: scalare ingredienti
        for key, prod in new_products.items():
            is_mod = (prod.get("modificato", False) if isinstance(prod, dict)
                      else getattr(prod, "modificato", False))
            if key not in old_products and not is_mod:
                for ing in (prod.get("ingredienti", []) if isinstance(prod, dict) else prod.ingredienti):
                    ing_id = ing.get("id") if isinstance(ing, dict) else ing.id
                    scaling[ing_id] = scaling.get(ing_id, 0) + qty_of(prod)

        # 3) Prodotti con quantità cambiata: delta positivo o negativo
        for key, prod in new_products.items():
            if key in old_products:
                # solo se non è un prodotto modificato
                is_mod = (prod.get("modificato", False) if isinstance(prod, dict)
                          else getattr(prod, "modificato", False))
                if not is_mod:
                    old_q = qty_of(old_products[key])
                    new_q = qty_of(prod)
                    delta = new_q - old_q
                    if delta != 0:
                        for ing in (prod.get("ingredienti", []) if isinstance(prod, dict) else prod.ingredienti):
                            ing_id = ing.get("id") if isinstance(ing, dict) else ing.id
                            scaling[ing_id] = scaling.get(ing_id, 0) + delta

        if scaling:
            ingrediente_model.modifica_disponibilita(scaling)
            self.aggiorna_disponibilita_prodotti(scaling, ingrediente_model)

        # Aggiorno poi l’ordine
        ord_obj.aggiorna_ordine(data, importo, pagamento, prodotti, stato, tavolo)
        print(f"Ordine con id {id} aggiornato correttamente.")

        # Refresh globale
        self.refresh_disponibilita_tutti_prodotti()
        return True

    def rimuovi_ordine(self, id):
        modello = Ordine()
        ord_obj = modello.ricerca_ordine_id(id)
        if ord_obj is None:
            print(f"Ordine con id {id} non trovato!")
            return False

        ingrediente_model = Ingrediente()
        scaling = {}
        for prod in ord_obj.prodotti:
            is_mod = prod.get("modificato", False) if isinstance(prod, dict) else getattr(prod, "modificato", False)
            if not is_mod:
                qty = prod.get("quantita", 1) if isinstance(prod, dict) else prod.quantita
                ings = prod.get("ingredienti", []) if isinstance(prod, dict) else prod.ingredienti
                for ing in ings:
                    ing_id = ing.get("id") if isinstance(ing, dict) else ing.id
                    scaling[ing_id] = scaling.get(ing_id, 0) - qty
        if scaling:
            ingrediente_model.modifica_disponibilita(scaling)
            self.aggiorna_disponibilita_prodotti(scaling, ingrediente_model)

        ord_obj.rimuovi_ordine()
        print(f"Ordine con id {id} rimosso correttamente.")

        # Aggiorna disponibilità prodotti globalmente
        self.refresh_disponibilita_tutti_prodotti()
        return True

    def visualizza_tutti(self):
        modello = Ordine()
        lista = modello.leggi_tutti_ordini()
        if lista:
            print("Lista degli ordini:")
            for o in lista:
                print(o)
        else:
            print("Nessun ordine trovato.")
