from dataclasses import dataclass

@dataclass
class Produit:
    taux_garanti: float=0.03 # taux minimum garanti, ex. 0.025
    taux_participation: float=0.85  #part des produits financiers reversée
    duree_fiscale: int = 8            # avant 8 ans, on perd l'avantage fiscal
    frais_gestion: float=0.01 # frais annuels sur l'épargne
    penalite_rachat: float=0.05 # pénalité en cas de rachat anticipé

@dataclass
class Projection:
    horizon: int = 20          # années
    n_scenarios: int = 1000
    taux_initial: float = 0.07  # point de départ : le TMM est à 7 % (BCT, octobre 2026)


@dataclass
class Portefeuille:
    epargne_moyenne: float = 20_000   # dinars par contrat (hypothèse)
    nombre_contrats: int = 25_000     # 25 000 x 20 000 = 500 millions de dinars
    age_min: int = 30
    age_max: int = 60

@dataclass
class   Allocation:
    bta: float = 0.60           # prêté à l'État
    obligations: float = 0.20   # prêté à des entreprises
    actions: float = 0.10       # actions de la bourse de Tunis
    liquidites: float = 0.10    # gardé disponible

@dataclass
class Projection:
    horizon: int = 20          # on regarde 20 ans dans le futur
    n_scenarios: int = 1000    # on imagine 1 000 futurs possibles
    taux_initial: float = 0.07 # le TMM est à 7 % (octobre 2026)    

if __name__ == "__main__":
    print(Produit())
    print(Allocation())
    