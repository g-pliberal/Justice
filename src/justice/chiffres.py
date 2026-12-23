"""Les chiffres du site, et leur source.

Un chiffre sans source est une opinion. Les chiffres du constat ne sont pas
écrits à la main dans les pages : chacun est déclaré ici, avec l'année à laquelle il se rapporte,
l'organisme qui le publie, **le document précis** où il se trouve et la date à
laquelle nous l'y avons vérifié, puis appelé par sa clé. La page « Sources »
se construit ensuite toute seule, et un chiffre qu'on ajouterait sans source ne
franchit pas les tests.

Trois règles, et elles sont tenues par des tests :

1. **Le document, pas le portail.** Renvoyer vers la page d'accueil d'un
   organisme n'est pas citer une source : c'est inviter le lecteur à chercher
   à notre place. Chaque chiffre porte le titre exact de la publication.
2. **La date de vérification, et sa péremption.** Un chiffre vérifié il y a
   deux ans n'est plus vérifié. ``verifie_le`` porte la date du dernier
   contrôle à la source ; au-delà de dix-huit mois, un test échoue.
3. **Le dénominateur est un chiffre comme un autre.** Une part de PIB suppose
   un PIB. Il est déclaré ici, avec sa source, comme le reste.

Les valeurs sont volontairement arrondies et introduites par « environ »,
« plus de », « de l'ordre de ». Ce site compare des ordres de grandeur — onze
juges pour cent mille habitants contre dix-huit — et un chiffre au dixième
près y donnerait une précision que la source, souvent, ne garantit pas
elle-même. Qui a besoin de la décimale suit le lien.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from html import escape

#: La date de la dernière campagne de vérification à la source.
DERNIERE_VERIFICATION = "2026-12-23"

#: Au-delà de ce délai, un chiffre vérifié cesse de l'être et un test échoue.
PEREMPTION_MOIS = 18


@dataclass(frozen=True)
class Source:
    """Un organisme qui publie, et l'endroit où il publie."""

    nom: str
    url: str
    detail: str = ""


SOURCES: dict[str, Source] = {
    "justice": Source(
        "Ministère de la Justice — service statistique ministériel",
        "https://www.justice.gouv.fr/documentation/etudes-et-statistiques",
        "Les « Références statistiques Justice », les « Chiffres clés de la"
        " Justice » et la collection « Infos rapides Justice », publiées par le"
        " service statistique, des études et de la recherche (SSER).",
    ),
    "penitentiaire": Source(
        "Ministère de la Justice — statistique mensuelle de la population détenue",
        "https://www.justice.gouv.fr/documentation/etudes-et-statistiques/statistiques-mensuelles-population-detenue-ecrouee-11",
        "La statistique mensuelle de la population écrouée et détenue :"
        " effectifs, places opérationnelles, densité par établissement. Elle"
        " paraît chaque mois et se révise : c'est la source la plus fraîche du"
        " site, et celle qui périme le plus vite.",
    ),
    "cepej": Source(
        "CEPEJ — Commission européenne pour l'efficacité de la justice",
        "https://www.coe.int/fr/web/cepej/evaluation-of-judicial-systems",
        "Le rapport d'évaluation des systèmes judiciaires européens, publié tous"
        " les deux ans par le Conseil de l'Europe. Il compte les juges, les"
        " procureurs et les budgets d'une quarantaine d'États sur les mêmes"
        " définitions — c'est ce qui le rend comparable.",
    ),
    "comptes": Source(
        "Cour des comptes",
        "https://www.ccomptes.fr/",
        "Rapports publics thématiques et insertions du rapport annuel"
        " consacrés à la justice, aux prisons et à l'exécution des peines.",
    ),
    "senat": Source(
        "Sénat — rapports et avis budgétaires",
        "https://www.senat.fr/",
        "Les rapports de la commission des finances et les avis de la commission"
        " des lois sur la mission « Justice » des lois de finances. Ils donnent, année après année, les crédits"
        " réels et l'état d'avancement des programmes annoncés.",
    ),
    "budget": Source(
        "Gouvernement — annexes budgétaires",
        "https://www.budget.gouv.fr/",
        "Les projets annuels de performances annexés aux projets de loi de"
        " finances : ce que l'État demande, mission par mission, et à quoi il"
        " le destine.",
    ),
    "insee": Source(
        "Insee — comptes nationaux",
        "https://www.insee.fr/fr/statistiques/8996855",
        "Les comptes de la Nation, qui donnent le produit intérieur brut en"
        " euros courants — le dénominateur de toute part de PIB citée ici.",
    ),
    "legifrance": Source(
        "Légifrance",
        "https://www.legifrance.gouv.fr/",
        "Le texte des lois citées. Les références sont données en entier —"
        " numéro et date — de sorte qu'elles se retrouvent par la recherche du"
        " site, dont les adresses d'article ne sont pas stables.",
    ),
    "cedh": Source(
        "Cour européenne des droits de l'homme",
        "https://hudoc.echr.coe.int/",
        "La base HUDOC : le texte intégral des arrêts cités.",
    ),
    "cevipof": Source(
        "CEVIPOF — Baromètre de la confiance politique",
        "https://www.sciencespo.fr/cevipof/fr/le-barometre-de-la-confiance-politique/",
        "L'enquête annuelle de Sciences Po sur la confiance des Français dans"
        " leurs institutions, dont la justice.",
    ),
    "calcul": Source(
        "Calcul du site",
        "https://github.com/g-pliberal/Justice",
        "Une opération, faite ici, entre des chiffres publiés ailleurs. Le"
        " calcul est écrit dans le code, la précision dit lesquels, et les"
        " nombres d'entrée sont eux-mêmes déclarés sur cette page.",
    ),
}


@dataclass(frozen=True)
class Chiffre:
    """Une valeur, ce qu'elle mesure, quand, d'où elle vient, et depuis quand.

    ``document`` est le titre exact de la publication — pas le nom de
    l'organisme, pas l'intitulé d'un portail. ``url`` mène au document
    lui-même quand son adresse est stable. ``verifie_le`` porte la date du
    dernier contrôle effectué à la source ; vide, le chiffre est signalé
    comme non revérifié sur la page « Sources », et il le reste tant que
    personne ne l'a rouvert.
    """

    valeur: str
    libelle: str
    precision: str
    source: str
    annee: str
    document: str
    url: str = ""
    verifie_le: str = ""

    def __post_init__(self) -> None:
        if self.source not in SOURCES:
            raise KeyError(f"source inconnue : {self.source}")
        if self.verifie_le:
            date.fromisoformat(self.verifie_le)

    @property
    def verifie(self) -> bool:
        return bool(self.verifie_le)

    @property
    def lien(self) -> str:
        """L'adresse du document, à défaut celle de l'organisme."""
        return self.url or SOURCES[self.source].url


V = DERNIERE_VERIFICATION
#: La campagne précédente : la date que gardent les chiffres non rouverts depuis.
V_SEPTEMBRE = "2026-09-21"

CHIFFRES: dict[str, Chiffre] = {
    # -- les moyens ----------------------------------------------------------
    "budget": Chiffre(
        "11,0 Md€",
        "Budget de la justice",
        "Crédits de paiement de la mission « Justice » au projet de loi de"
        " finances pour 2027, hors contribution au compte d'affectation"
        " spéciale « Pensions » : 10 964 M€, dont 5 516 M€ de salaires. Pensions"
        " comprises, la mission pèse 13 432 M€ — tout le site raisonne hors"
        " pensions, et le dit chaque fois qu'il cite ce périmètre. Le budget a"
        " été adopté le 18 décembre 2026 ; nous citons le projet, dont les"
        " montants définitifs peuvent s'écarter légèrement.",
        "budget", "projet de loi pour 2027",
        "Projet annuel de performances de la mission « Justice », annexe au projet"
        " de loi de finances pour 2027",
        "https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128243/file/PAP%202027%20-%20Justice.pdf",
        V,
    ),
    "budget_cible": Chiffre(
        "10,7 Md€",
        "La cible pour 2027",
        "Trajectoire fixée par la loi n° 2023-1059 du 20 novembre 2023"
        " d'orientation et de programmation du ministère de la justice"
        " 2023-2027 : 10 691 M€ hors pensions. Le projet de budget pour 2027"
        " la dépasse : le Gouvernement l'établit à 312 M€ au-dessus de l'annuité"
        " votée, sur un périmètre qui a légèrement bougé depuis. C'est sur les"
        " places de prison que le compte n'y est pas.",
        "senat", "2027",
        "Rapport général sur le projet de loi de finances pour 2026 —"
        " mission « Justice », commission des finances du Sénat",
        "https://www.senat.fr/rap/l25-139-317/l25-139-317_mono.html",
        V_SEPTEMBRE,
    ),
    "pib": Chiffre(
        "2 991 Md€",
        "Produit intérieur brut",
        "PIB de la France en 2025, en euros courants. Il n'est cité sur aucune"
        " page : il est ici parce qu'il est le dénominateur de la part de PIB"
        " ci-dessous, et qu'une division dont on cache le diviseur n'est pas"
        " une source.",
        "insee", "2025",
        "Les comptes de la Nation en 2025, Insee Première n° 2105",
        "https://www.insee.fr/fr/statistiques/8996855",
        V_SEPTEMBRE,
    ),
    "part_pib": Chiffre(
        "environ 0,37 %",
        "Part du PIB",
        "Budget 2027 de la mission « Justice » hors pensions rapporté au dernier"
        " PIB annuel publié, celui de 2025 : 10,96 ÷ 2 991. Pensions comprises,"
        " 0,45 %. Rapportée au PIB de 2027, encore inconnu, la part serait un"
        " peu plus basse. Les comparaisons internationales de budget ne"
        " retiennent pas toutes le même périmètre, et la France y inclut ses"
        " prisons quand d'autres États ne le font pas.",
        "calcul", "budget 2027, PIB 2025",
        "Division des deux chiffres déclarés ci-dessus, faite dans le code du"
        " site",
        "https://github.com/g-pliberal/Justice/blob/main/src/justice/chiffres.py",
        V,
    ),
    "juges": Chiffre(
        "11,8",
        "Juges pour 100 000 habitants",
        "Juges professionnels en France, juges administratifs compris. La médiane"
        " des États du Conseil de l'Europe est de 18,4. Le Conseil de l'Europe"
        " confirme une médiane d'environ 18 ; nous n'avons pas pu ouvrir le"
        " rapport lui-même pour la valeur française. L'édition précédente"
        " donnait 11,3 et 17,6 : la France progresse, l'Europe aussi, et l'écart"
        " ne se réduit pas.",
        "cepej", "édition 2026, données 2025",
        "Systèmes judiciaires européens — rapport d'évaluation de la CEPEJ,"
        " édition 2026, d'après le compte rendu d'Actu-Juridique du 7 décembre"
        " 2026",
        "https://www.actu-juridique.fr/justice/justice-justice/rapport-cepej-la-france-en-tres-legere-progression-mais-toujours-a-la-traine/",
        "",
    ),
    "procureurs": Chiffre(
        "3,4",
        "Procureurs pour 100 000 habitants",
        "France, hors délégués du procureur. La médiane des États du Conseil de"
        " l'Europe est de 11,8 : près de trois fois et demie plus. Le Conseil de"
        " l'Europe confirme une médiane d'environ 12 ; nous n'avons pas pu"
        " ouvrir le rapport lui-même pour la valeur française.",
        "cepej", "édition 2026, données 2025",
        "Systèmes judiciaires européens — rapport d'évaluation de la CEPEJ,"
        " édition 2026, d'après le compte rendu d'Actu-Juridique du 7 décembre"
        " 2026",
        "https://www.actu-juridique.fr/justice/justice-justice/rapport-cepej-la-france-en-tres-legere-progression-mais-toujours-a-la-traine/",
        "",
    ),
    "magistrats": Chiffre(
        "environ 10 000",
        "Magistrats judiciaires",
        "9 989 équivalents temps plein au 31 décembre 2024, siège et parquet"
        " confondus. Les juges administratifs, que la CEPEJ compte avec les"
        " autres, n'y sont pas.",
        "justice", "fin 2024",
        "Références statistiques Justice, édition 2025, chapitre 1, tableau 3",
        "https://www.justice.gouv.fr/sites/default/files/2026-01/RSJ2025%20chapitre%201.pdf",
        V,
    ),
    "recrutements": Chiffre(
        "+1 500 magistrats",
        "Recrutements programmés",
        "Et +1 800 greffiers d'ici 2027, prévus par la loi de programmation du"
        " 20 novembre 2023. Le projet de budget pour 2027 crée 287 emplois de"
        " magistrat et 334 de greffier, et le ministère estime que la cible sera"
        " atteinte fin 2027.",
        "senat", "2023-2027",
        "Rapport général sur le projet de loi de finances pour 2027 —"
        " mission « Justice », commission des finances du Sénat",
        "https://www.senat.fr/rap/l26-156-318/l26-156-318_mono.html",
        V,
    ),
    # -- les délais ----------------------------------------------------------
    "delai_civil": Chiffre(
        "près de 8 mois",
        "Une affaire civile en première instance",
        "7,9 mois en moyenne devant les tribunaux judiciaires, hors divorces et"
        " autres ruptures d'union. Un quart des affaires dépasse 8,7 mois ; la"
        " moitié se termine en moins de 4,4 mois.",
        "justice", "2024",
        "Références statistiques Justice, édition 2025, chapitre 4",
        "https://www.justice.gouv.fr/sites/default/files/2026-01/RSJ2025%20chapitre%204.pdf",
        V,
    ),
    "delai_appel": Chiffre(
        "près de 14 mois",
        "Puis l'appel",
        "13,7 mois en moyenne devant une cour d'appel, fond et référés"
        " confondus, et 17,1 mois pour les seules affaires au fond. Ce délai"
        " s'ajoute à la première instance.",
        "justice", "2024",
        "Références statistiques Justice, édition 2025, chapitre 4",
        "https://www.justice.gouv.fr/sites/default/files/2026-01/RSJ2025%20chapitre%204.pdf",
        V,
    ),
    "delai_prudhommes": Chiffre(
        "près de 16 mois",
        "Un litige prud'homal",
        "15,8 mois en moyenne devant un conseil de prud'hommes, hors référé —"
        " et plus de six jugements au fond sur dix y sont frappés d'appel"
        " (62,3 % en 2023).",
        "justice", "2024",
        "Références statistiques Justice, édition 2025, chapitre 4",
        "https://www.justice.gouv.fr/sites/default/files/2026-01/RSJ2025%20chapitre%204.pdf",
        V,
    ),
    "delai_instruction": Chiffre(
        "environ 3 ans",
        "Une information judiciaire",
        "36,4 mois en moyenne entre l'ouverture d'un dossier confié à un juge"
        " d'instruction et sa clôture ; la moitié des dossiers est close en"
        " moins de 27,8 mois.",
        "justice", "2025",
        "Références statistiques Justice, édition 2026, fiche 10.4",
        "https://www.justice.gouv.fr/sites/default/files/2026-07/RSJ2026%2010_4.pdf",
        V,
    ),
    # -- le pénal ------------------------------------------------------------
    "reponse_penale": Chiffre(
        "près de 88 %",
        "Taux de réponse pénale",
        "87,8 % en 2025, après 86,5 % en 2024. Part des affaires"
        " « poursuivables » — auteur identifié, infraction caractérisée — qui"
        " reçoivent une réponse du parquet. Le taux ne dit rien des affaires"
        " sans auteur connu, qui sont la majorité des affaires traitées.",
        "justice", "2025",
        "Chiffres clés de la Justice, édition 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-10/Chiffres_cles_Justice_2026.pdf",
        V,
    ),
    "classement_auteur": Chiffre(
        "environ 6 affaires sur 10",
        "Sans auteur identifié",
        "2,53 millions d'affaires sans mis en cause sur 4,24 millions traitées"
        " par les parquets, soit 59,6 % : l'essentiel de l'écart entre ce que"
        " vivent les victimes et le taux de réponse pénale. La proportion était"
        " de 56 % en 2024.",
        "justice", "2025",
        "Chiffres clés de la Justice, édition 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-10/Chiffres_cles_Justice_2026.pdf",
        V,
    ),
    "execution_1an": Chiffre(
        "environ 79 %",
        "Peines fermes exécutées dans l'année",
        "Taux de mise à exécution des peines d'emprisonnement ferme un an"
        " après le jugement ; il est de l'ordre de 57 % au moment même du"
        " jugement. Le ministère publie plusieurs mesures de l'exécution, sur"
        " des périmètres et des définitions qui ne se recoupent pas : une"
        " publication antérieure, sur les peines devenues exécutoires en 2016,"
        " donnait 30 % à l'audience et plus de 70 % à un an. Que le même fait"
        " se mesure de trois façons est en soi le problème.",
        "justice", "2024",
        "Références statistiques Justice, édition 2024, chapitre 12"
        " « L'exécution et l'application des peines »",
        "https://www.justice.gouv.fr/sites/default/files/2024-12/RSJ2024%20Chapitre%2012.pdf",
        V_SEPTEMBRE,
    ),
    "execution_5ans": Chiffre(
        "90 à 92 %",
        "Peines fermes exécutées à cinq ans",
        "Taux de mise à exécution cinq ans après que la peine est devenue"
        " exécutoire, stable depuis plusieurs années. C'est le chiffre que le"
        " ministère publie ; c'est son complément qui nous intéresse.",
        "justice", "2024",
        "Références statistiques Justice, édition 2024, chapitre 12"
        " « L'exécution et l'application des peines »",
        "https://www.justice.gouv.fr/sites/default/files/2024-12/RSJ2024%20Chapitre%2012.pdf",
        V_SEPTEMBRE,
    ),
    "peines_perdues": Chiffre(
        "8 à 10 %",
        "Peines fermes jamais exécutées",
        "Complément à 100 du taux de mise à exécution à cinq ans publié"
        " ci-dessus. Passé ce délai, le taux ne bouge plus : ces peines-là ne"
        " seront pas exécutées. Nous n'en donnons pas le nombre absolu, faute"
        " de série publiée du stock — et c'est cette absence-là, et non"
        " l'absence de toute statistique, qui justifie la mesure 11.",
        "calcul", "2024",
        "Complément à 100 du taux publié par le ministère, calculé dans le"
        " code du site",
        "https://github.com/g-pliberal/Justice/blob/main/src/justice/chiffres.py",
        V_SEPTEMBRE,
    ),
    "recidive": Chiffre(
        "61,7 %",
        "Recondamnés dans les cinq ans",
        "Part des personnes sorties de prison en 2017 condamnées à nouveau pour"
        " une infraction commise dans les cinq ans suivant leur libération,"
        " après 61,6 % pour les sortants de 2016. Une étude plus ancienne, sur"
        " les sortants de 2002, donnait 59 % : les définitions diffèrent, et"
        " l'écart ne se lit pas comme une hausse.",
        "justice", "sortants 2017, publié en avril 2026",
        "Guillaume Grosbois et Evan Le Bihan, « Sortants de prison en 2021 :"
        " stabilité de la récidive un an après la libération », Infos rapides"
        " Justice n° 37, SSER",
        "https://www.justice.gouv.fr/sites/default/files/2026-04/Infos_Rapides_Justice_n37.pdf",
        V,
    ),
    "recidive_1an": Chiffre(
        "34,2 %",
        "Recondamnés dans l'année",
        "Part des personnes sorties de prison en 2021 condamnées à nouveau pour"
        " une infraction commise dans l'année suivant leur libération. Le taux"
        " est de 37,0 % après une sortie sèche et de 29,5 % après une sortie"
        " aménagée, mais les deux publics ne sont pas les mêmes : cet écart ne"
        " mesure pas, à lui seul, l'effet de l'aménagement. Aucun taux n'est"
        " publié par établissement.",
        "justice", "sortants 2021, publié en avril 2026",
        "Guillaume Grosbois et Evan Le Bihan, « Sortants de prison en 2021 :"
        " stabilité de la récidive un an après la libération », Infos rapides"
        " Justice n° 37, SSER",
        "https://www.justice.gouv.fr/sites/default/files/2026-04/Infos_Rapides_Justice_n37.pdf",
        V,
    ),
    "incriminations": Chiffre(
        "plus de 17 000",
        "Infractions pénales en vigueur",
        "Nombre d'entrées de la nomenclature NATINF, que le ministère publie et"
        " met à jour chaque trimestre : 17 239 en octobre 2026, d'après"
        " natinfo.app, un site indépendant qui exploite ce fichier. Elle va du"
        " crime à la contravention et compte séparément les variantes d'une même"
        " infraction : c'est un nombre de cas prévus par les textes, pas"
        " d'interdits distincts.",
        "justice", "octobre 2026",
        "Liste des infractions en vigueur de la nomenclature NATINF, direction"
        " des affaires criminelles et des grâces",
        "https://www.justice.gouv.fr/documentation/ressources/liste-infractions-vigueur-nomenclature-natinf",
        V,
    ),
    # -- la prison -----------------------------------------------------------
    "detenus": Chiffre(
        "près de 91 000",
        "Personnes détenues",
        "90 937 personnes détenues au 1er octobre 2026, soit 7,2 % de plus en un"
        " an. Les chiffres de cette section sont tous pris à la même date, pour"
        " qu'ils se rapportent les uns aux autres.",
        "penitentiaire", "1er octobre 2026",
        "Statistique des établissements et des personnes écrouées en France,"
        " au 1er octobre 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-11/statistique_etablissements_personnes_ecrouees_01102026.pdf",
        V,
    ),
    "places": Chiffre(
        "environ 63 500",
        "Places opérationnelles",
        "63 452 places au 1er octobre 2026, cellules indisponibles déduites."
        " L'écart avec l'effectif détenu — 27 485 personnes — est le nombre de"
        " places qui manquent.",
        "penitentiaire", "1er octobre 2026",
        "Statistique des établissements et des personnes écrouées en France,"
        " au 1er octobre 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-11/statistique_etablissements_personnes_ecrouees_01102026.pdf",
        V,
    ),
    "densite": Chiffre(
        "plus de 143 %",
        "Densité carcérale",
        "Rapport des détenus aux places au 1er octobre 2026, hors places pour"
        " mineurs. Quarante établissements ou quartiers atteignent ou dépassent"
        " 200 %.",
        "penitentiaire", "1er octobre 2026",
        "Statistique des établissements et des personnes écrouées en France,"
        " au 1er octobre 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-11/statistique_etablissements_personnes_ecrouees_01102026.pdf",
        V,
    ),
    "densite_maison_arret": Chiffre(
        "178 %",
        "Densité en maison d'arrêt",
        "Là où sont détenus les prévenus — présumés innocents — et les"
        " condamnés à de courtes peines. C'est la densité qui compte : la"
        " moyenne du parc est tirée vers le bas par les établissements pour"
        " peine, qui fonctionnent en cellule individuelle.",
        "penitentiaire", "1er octobre 2026",
        "Statistique des établissements et des personnes écrouées en France,"
        " au 1er octobre 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-11/statistique_etablissements_personnes_ecrouees_01102026.pdf",
        V,
    ),
    "matelas": Chiffre(
        "près de 9 000",
        "Matelas au sol",
        "8 959 personnes détenues dormaient sur un matelas posé à même le sol"
        " au 1er octobre 2026, faute de lit, contre 5 895 un an plus tôt :"
        " 52 % de plus.",
        "penitentiaire", "1er octobre 2026",
        "Statistique des établissements et des personnes écrouées en France,"
        " au 1er octobre 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-11/statistique_etablissements_personnes_ecrouees_01102026.pdf",
        V,
    ),
    "cedh": Chiffre(
        "30 janvier 2020",
        "Condamnation de la France",
        "Arrêt J.M.B. et autres c. France : la Cour européenne des droits de"
        " l'homme juge les conditions de détention contraires à l'article 3 de"
        " la Convention et demande à la France de résorber la surpopulation."
        " Six ans après, l'effectif détenu a augmenté de plus d'un quart.",
        "cedh", "2020",
        "J.M.B. et autres c. France, requêtes n° 9671/15 et 31 autres,"
        " arrêt du 30 janvier 2020",
        "https://hudoc.echr.coe.int/fre?i=001-200446",
        V,
    ),
    "cout_detention": Chiffre(
        "environ 126 €",
        "Coût d'une journée de détention",
        "Coût moyen par personne détenue et par jour, tous établissements"
        " confondus — soit 45 990 € par an. C'est aussi l'hypothèse qui chiffre"
        " le fonctionnement des places nouvelles de notre programme.",
        "senat", "avis de novembre 2026",
        "Avis sur le projet de loi de finances pour 2027 — programme"
        " « Administration pénitentiaire », commission des lois du Sénat",
        "https://www.senat.fr/rap/a26-162-6/a26-162-6-syn.pdf",
        V,
    ),
    "cout_place": Chiffre(
        "environ 270 000 €",
        "Coût d'une place de prison",
        "Coût moyen constaté à la place nette du « plan 15 000 », toutes"
        " opérations confondues. Le plan, lancé en 2017 pour 2027, est"
        " réévalué de 3,9 à 5,7 Md€ et repoussé à 2031 : c'est le chiffre qui"
        " commande tout programme de construction, y compris le nôtre.",
        "comptes", "2025",
        "Cour des comptes, « Le plan 15 000 places de prison : une ambition"
        " forte, une concrétisation laborieuse »",
        "https://www.ccomptes.fr/fr/publications/le-plan-15000-places-de-prison-une-ambition-forte-une-concretisation-laborieuse",
        V_SEPTEMBRE,
    ),
    "places_livrees": Chiffre(
        "6 111 sur 15 000",
        "Places de prison livrées",
        "Places nettes livrées au titre du « plan 15 000 », d'après le bilan"
        " dressé en novembre 2026, soit 41 % de la cible neuf ans après son"
        " lancement. Un programme de construction s'apprécie aux places livrées,"
        " pas aux places annoncées.",
        "senat", "novembre 2026",
        "Avis sur le projet de loi de finances pour 2027 — programme"
        " « Administration pénitentiaire », commission des lois du Sénat",
        "https://www.senat.fr/rap/a26-162-6/a26-162-6-syn.pdf",
        V,
    ),
    # -- le civil et l'économique -------------------------------------------
    "juges_consulaires": Chiffre(
        "environ 3 400",
        "Juges consulaires bénévoles",
        "3 379 au 30 septembre 2025. Les tribunaux de commerce sont composés de"
        " chefs d'entreprise élus par leurs pairs, non rémunérés. Depuis le"
        " 1er janvier 2025, douze d'entre eux sont devenus, à titre"
        " expérimental, des tribunaux des activités économiques.",
        "justice", "30 septembre 2025",
        "Inspection générale de la justice, « Mission d'évaluation relative aux"
        " fonds de concours des tribunaux de commerce et des tribunaux des"
        " activités économiques », rapport n° 005-26, février 2026, p. 11",
        "https://www.justice.gouv.fr/sites/default/files/2026-07/rapport_mission_fonds_concours_tribunaux.pdf",
        V,
    ),
    "aide_juridictionnelle": Chiffre(
        "environ 700 M€",
        "Aide juridictionnelle",
        "704 M€ dépensés en 2025, après 657 M€ en 2024, pour l'accès au juge des"
        " justiciables sans ressources suffisantes : près d'un million"
        " d'admissions dans l'année.",
        "justice", "2025",
        "Chiffres clés de la Justice, édition 2026",
        "https://www.justice.gouv.fr/sites/default/files/2026-10/Chiffres_cles_Justice_2026.pdf",
        V,
    ),
    "confiance": Chiffre(
        "45 %",
        "Français qui font confiance à la justice",
        "Part des personnes interrogées déclarant faire confiance à la justice en"
        " janvier 2026, après 44 % en février 2023. Depuis 2012, elle n'a dépassé"
        " la moitié que deux fois, en 2015 et en juin 2022.",
        "cevipof", "janvier 2026",
        "Guillaume Farde, « La confiance police-justice-population en 2026 :"
        " l'aggravation des fractures », note de recherche du CEVIPOF, octobre"
        " 2026 (Baromètre de la confiance politique, vague 17)",
        "https://www.sciencespo.fr/cevipof/sites/sciencespo.fr.cevipof/files/NoteBCP_GF_ConfianceJustice_oct2026_VF.pdf",
        V,
    ),
}


def chiffre(cle: str) -> Chiffre:
    return CHIFFRES[cle]


def valeur(cle: str) -> str:
    """La valeur seule, pour l'écrire au fil d'une phrase, en or."""
    return f'<strong class="cle-texte">{escape(CHIFFRES[cle].valeur)}</strong>'


def verifies() -> tuple[int, int]:
    """Combien de chiffres ont été revérifiés à la source, sur combien."""
    return sum(1 for c in CHIFFRES.values() if c.verifie), len(CHIFFRES)


def fiche(cle: str) -> str:
    """Une fiche : la valeur, ce qu'elle mesure, la précision et la source."""
    c = CHIFFRES[cle]
    s = SOURCES[c.source]
    return (
        '<div class="fiche">'
        f'<p class="valeur">{escape(c.valeur)}</p>'
        f'<p class="etiquette">{escape(c.libelle)}</p>'
        f'<p class="precision">{escape(c.precision)} '
        f'<a href="{c.lien}">{escape(s.nom.split(" — ")[0])}</a>, {escape(c.annee)}.</p>'
        "</div>"
    )


def fiches(*cles: str, reperes: bool = True) -> str:
    classe = "fiches reperes" if reperes else "fiches"
    return f'<div class="{classe}">' + "".join(fiche(cle) for cle in cles) + "</div>"
