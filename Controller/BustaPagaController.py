from Model.busta_paga import BustaPaga
from Model.dipendente import Dipendente

class BustaPagaController:
    def __init__(self):
        pass

    def aggiungi_busta_paga(self, id_busta: int, dipendente: Dipendente, mensilita, stipendio: float):
        bp = BustaPaga(id_busta, dipendente, mensilita, stipendio)
        bp.aggiungi_busta_paga(id_busta, dipendente, mensilita, stipendio)
        print(f"Busta paga {id_busta} aggiunta per il dipendente {dipendente.nome}.")
        return True

    def aggiorna_busta_paga(self, id_busta: int, dipendente: Dipendente = None, mensilita = None, stipendio: float = None):
        bp = BustaPaga(None, None, None, None)
        lista_buste = bp._load()
        for record in lista_buste:
            if record["id"] == id_busta:
                if dipendente:
                    record["dipendente"] = {
                        "id": dipendente.id_dipendente,
                        "nome": dipendente.nome
                    }
                if mensilita:
                    record["mensilità"] = mensilita
                if stipendio is not None:
                    record["stipendio"] = stipendio
                bp._save(lista_buste)
                print(f"Busta paga {id_busta} aggiornata.")
                return True
        print(f"Busta paga {id_busta} non trovata.")
        return False

    def rimuovi_busta_paga(self, id_busta: int):
        bp = BustaPaga(None, None, None, None)
        lista_buste = bp._load()
        for record in lista_buste:
            if record["id"] == id_busta:
                lista_buste.remove(record)
                bp._save(lista_buste)
                print(f"Busta paga {id_busta} rimossa.")
                return True
        print(f"Busta paga {id_busta} non trovata.")
        return False

    def visualizza_tutte(self):
        bp = BustaPaga(None, None, None, None)
        lista_buste = bp._load()
        if lista_buste:
            print("Lista delle buste paga:")
            for record in lista_buste:
                print(record)
        else:
            print("Nessuna busta paga trovata.")

    def get_buste_per_dipendente(self, dipendente: Dipendente):
        """
        Restituisce la lista delle buste paga associate al dipendente.
        """
        return BustaPaga.get_buste_per_dipendente(dipendente)

    def get_next_busta_id(self):
        bp = BustaPaga(None, None, None, None)
        lista = bp._load()
        if not lista:
            return 1
        else:
            return max(record["id"] for record in lista) + 1
