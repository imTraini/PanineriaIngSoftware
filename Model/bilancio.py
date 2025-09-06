from datetime import date
from Model.costo_fisso import CostoFisso
from Model.busta_paga import BustaPaga
from Model.ordine import Ordine

class Bilancio:
    def __init__(self):
        self.costi_fissi = []
        self.buste_paga = []
        self.ordini = []
        self.totale_ricavi = 0.0

    def aggiungi_costo_fisso(self, costo_fisso: CostoFisso):
        self.costi_fissi.append(costo_fisso)

    def aggiungi_busta_paga(self, busta_paga: BustaPaga):
        self.buste_paga.append(busta_paga)

    def aggiungi_ordine(self, ordine: Ordine):
        self.ordini.append(ordine)

    def calcola_totali_periodo(self, inizio: date, fine: date):
        # Totali dai costi fissi
        totale_costi_fissi = sum(
            costo.importo for costo in self.costi_fissi if inizio <= costo.data <= fine
        )
        # Totali dalle buste paga
        totale_buste_paga = sum(
            bp.stipendio for bp in self.buste_paga if inizio <= bp.mensilita <= fine
        )
        totale_costi = totale_costi_fissi + totale_buste_paga
        # Totali dai ricavi (ordini)
        totale_ricavi = sum(
            ordine.importo for ordine in self.ordini if inizio <= ordine.data <= fine
        )
        self.totale_ricavi = totale_ricavi
        risultato = totale_ricavi - totale_costi
        return {
            "totale_costi_fissi": totale_costi_fissi,
            "totale_buste_paga": totale_buste_paga,
            "totale_costi": totale_costi,
            "totale_ricavi": totale_ricavi,
            "risultato": risultato
        }

    def __str__(self):
        totale_costi = sum(c.importo for c in self.costi_fissi) + sum(bp.stipendio for bp in self.buste_paga)
        totale_ricavi = sum(ordine.importo for ordine in self.ordini)
        return (f"Bilancio Globale:\n"
                f"Totale Costi: €{totale_costi:.2f}\n"
                f"Totale Ricavi: €{totale_ricavi:.2f}")
