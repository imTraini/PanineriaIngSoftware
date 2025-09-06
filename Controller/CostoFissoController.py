from Model.costo_fisso import CostoFisso
from datetime import date

class CostoFissoController:
    def __init__(self):
        pass

    def aggiungi_costo_fisso(self, nome, importo, descrizione, data):
        model = CostoFisso(0, "", 0.0)
        print("Aggiungo costo fisso:", nome, importo, descrizione, data)  # Debug
        model.aggiungi_costo_fisso(nome, importo, descrizione, data)
        print("Costo fisso aggiunto")

    def aggiorna_costo_fisso(self, id_costo, nome, importo, descrizione, data):
        model = CostoFisso(0, "", 0.0)
        lista = model._load()
        trovato = False
        for record in lista:
            if record["id"] == id_costo:
                record["nome"] = nome
                record["importo"] = importo
                record["descrizione"] = descrizione
                record["data"] = data
                trovato = True
                break
        if trovato:
            model._save(lista)
        else:
            print("Costo fisso con ID", id_costo, "non trovato per aggiornamento.")

    def rimuovi_costo_fisso(self, id_costo):
        model = CostoFisso(0, "", 0.0)
        lista = model._load()
        nuovo_lista = [record for record in lista if record["id"] != id_costo]
        model._save(nuovo_lista)

    def visualizza_tutti(self):
        """
        Visualizza tutti i costi fissi salvati.
        """
        modello = CostoFisso(0, "", 0)
        lista_costi = modello._load()
        if lista_costi:
            print("Lista dei costi fissi:")
            for record in lista_costi:
                print(record)
        else:
            print("Nessun costo fisso trovato.")
