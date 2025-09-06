from datetime import date
from Model.bilancio import Bilancio
from Model.costo_fisso import CostoFisso
from Model.busta_paga import BustaPaga
from Model.ordine import Ordine
from Model.dipendente import Dipendente

def safe_float(val):
    try:
        if val is None or val == "":
            return 0.0
        return float(val)
    except Exception as e:
        print("safe_float error:", e, "val=", val)
        return 0.0

def safe_date(val):
    try:
        if val is None:
            return date.today()
        if isinstance(val, date):
            return val
        if isinstance(val, str):
            try:
                return date.fromisoformat(val.split(' ')[0])
            except ValueError:
                return date.today()
        return date.today()
    except Exception as e:
        print("safe_date error:", e, "val=", val)
        return date.today()

class BilancioController:
    def __init__(self):
        self.bilancio = Bilancio()
        self.carica_dati()

    def carica_dati(self):
        costo_model = CostoFisso(0, "", 0.0)
        lista_cf = costo_model._load()
        self.bilancio.costi_fissi = [
            CostoFisso(
                record["id"],
                record["nome"],
                safe_float(record.get("importo")),
                record["descrizione"],
                safe_date(record.get("data"))
            )
            for record in lista_cf
        ]

        dummy = Dipendente(0, "Dummy", "", 0, "dummy")
        bp_model = BustaPaga(None, dummy, None, 0.0)
        lista_bp = bp_model._load()
        self.bilancio.buste_paga = [
            BustaPaga(
                record["id"],
                dummy,
                safe_date(record.get("mensilità")),
                safe_float(record.get("stipendio"))
            )
            for record in lista_bp
        ]
        try:
            o = Ordine(None, None, 0.0, None, None, None, None)
            lista_ordini = o.leggi_tutti_ordini()  # Lista di dizionari
            # Filtra solo i record con pagamento True
            lista_pagati = [record for record in lista_ordini if record.get("pagamento") == True]
            ordini_pagati = []
            for record in lista_pagati:
                importo_val = safe_float(record.get("importo"))
                data_val = safe_date(record.get("data"))
                ordine_obj = Ordine(
                    id=record.get("id"),
                    data=data_val,
                    importo=importo_val,
                    pagamento=True,
                    prodotti=record.get("prodotti", []),
                    stato=record.get("stato", ""),
                    tavolo=record.get("tavolo", None)
                )
                ordini_pagati.append(ordine_obj)
            self.bilancio.ordini = ordini_pagati
        except Exception as e:
            print("Ordini non caricati:", e)
            self.bilancio.ordini = []

    def aggiungi_costo_fisso(self, id_costo: int, nome: str, importo: float, descrizione: str = "", data: date = None):
        if data is None:
            data = date.today()
        costo = CostoFisso(id_costo, nome, importo, descrizione, data)
        self.bilancio.aggiungi_costo_fisso(costo)
        print(f"Costo fisso '{nome}' aggiunto.")

    def aggiungi_busta_paga(self, id_busta: int, dipendente: Dipendente, mensilita, stipendio: float):
        busta = BustaPaga(id_busta, dipendente, mensilita, stipendio)
        self.bilancio.aggiungi_busta_paga(busta)
        print(f"Busta paga {id_busta} aggiunta per il dipendente {dipendente.nome}.")

    def calcola_totali_periodo(self, inizio: date, fine: date):
        # Filtra ordini, costi fissi e buste paga in base al periodo
        ordini_filtrati = [
            ordine for ordine in self.bilancio.ordini
            if isinstance(ordine.data, date) and inizio <= ordine.data <= fine  # Filtraggio per data ordine
        ]

        # Calcola i totali con i dati filtrati
        totale_costi_fissi = sum(costo.importo for costo in self.bilancio.costi_fissi if inizio <= costo.data <= fine)
        totale_buste_paga = sum(busta.stipendio for busta in self.bilancio.buste_paga if inizio <= busta.mensilita <= fine)
        totale_ricavi = sum(ordine.importo for ordine in ordini_filtrati)
        totale_costi = totale_costi_fissi + totale_buste_paga
        risultato = totale_ricavi - totale_costi

        return {
            "totale_costi_fissi": totale_costi_fissi,
            "totale_buste_paga": totale_buste_paga,
            "totale_costi": totale_costi,
            "totale_ricavi": totale_ricavi,
            "risultato": risultato
        }

    def visualizza_bilancio_globale(self):
        print(self.bilancio)
