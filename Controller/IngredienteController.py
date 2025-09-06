import os
from Model.ingrediente import Ingrediente
from Model.prodotto import Prodotto
from Controller.ProdottoController import ProdottoController

class IngredienteController:
    def __init__(self):
        self.ingrediente_model = Ingrediente()
        self.prod_model = Prodotto()
        self.prod_controller = ProdottoController()

    def __refresh_disponibilita_tutti_prodotti(self):
        """
        Ricontrolla tutti i prodotti e setta disponibile=False
        se uno qualsiasi dei suoi ingredienti è a 0.
        """
        tutti_prodotti = self.prod_model.leggi_tutti_i_prodotti()
        for prod in tutti_prodotti:
            ingreds = prod.get("ingredienti", [])
            disponibile = all(
                self.ingrediente_model.get_quantita(ing["id"]) > 0
                for ing in ingreds
            )
            if prod.get("disponibile") != disponibile:
                self.prod_controller.aggiorna_prodotto(
                    prod["id"],
                    disponibile=disponibile
                )

    def aggiungi_ingrediente(self, nome, descrizione, allergeni, quantita):
        if self.ingrediente_model.ricerca_ingrediente_nome(nome) is not None:
            print(f"Ingrediente '{nome}' già esistente!")
            return False

        nuovo = Ingrediente()
        nuovo.aggiungi_ingrediente(nome, descrizione, allergeni, quantita)
        print(f"Ingrediente '{nome}' aggiunto correttamente.")

        self.__refresh_disponibilita_tutti_prodotti()
        return True

    def aggiorna_ingrediente(self, id, nome=None, descrizione=None, allergeni=None, quantita=None):
        ing = self.ingrediente_model.ricerca_ingrediente_id(id)
        if ing is None:
            print(f"Ingrediente con id {id} non trovato!")
            return False

        ing.aggiorna_ingrediente(nome, descrizione, allergeni, quantita)
        print(f"Ingrediente con id {id} aggiornato.")

        self.__refresh_disponibilita_tutti_prodotti()
        return True

    def rimuovi_ingrediente(self, id):
        ing = self.ingrediente_model.ricerca_ingrediente_id(id)
        if ing is None:
            print(f"Ingrediente con id {id} non trovato!")
            return False

        ing.rimuovi_ingrediente()
        print(f"Ingrediente con id {id} rimosso.")

        self.__refresh_disponibilita_tutti_prodotti()
        return True

    def visualizza_tutti(self):
        lista = self.ingrediente_model.leggi_tutti_gli_ingredienti()
        if lista:
            print("Lista degli ingredienti:")
            for ing in lista:
                print(ing)
        else:
            print("Nessun ingrediente trovato.")

    def ricerca_ingrediente_nome(self, nome):
        """
        Restituisce una lista di ingredienti
        in cui il nome contiene (case-insensitive) la stringa passata.
        """
        ingredienti = self.ingrediente_model.leggi_tutti_gli_ingredienti()
        return [
            ing for ing in ingredienti
            if nome.lower() in ing.get("nome", "").lower()
        ]
