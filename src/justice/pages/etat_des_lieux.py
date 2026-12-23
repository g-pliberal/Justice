"""L'état des lieux : ce que la France fait aujourd'hui.

Cette page n'engage que ses sources. Elle décrit les moyens, les délais et les
textes en vigueur, sans en tirer de conclusion : la conclusion est dans les
pages suivantes, et le lecteur doit pouvoir lire celle-ci même s'il ne partage
aucune de nos idées.
"""

from ..chiffres import fiches, valeur
from ..gabarit import (
    affiche, barres, carte, encadre, note, plan, section, suite,
)

TITRE = "État des lieux"
DESCRIPTION = (
    "Combien la France dépense pour sa justice, combien elle emploie de"
    " magistrats, combien de temps elle met à juger, et quels textes régissent"
    " tout cela depuis 2019. Chiffres sourcés et datés, sans commentaire."
)


def corps() -> str:
    return "\n".join([
        affiche(
            "Le constat",
            "Une institution pauvre, lente, et dont la loi change tous les deux ans",
            "La justice française coûte " + valeur("part_pib") + " du produit"
            " intérieur brut, emploie un tiers de juges de moins par habitant que la"
            " médiane européenne et plus de trois fois moins de procureurs. Voici"
            " ce que les sources publiques permettent d'établir, avant toute"
            " opinion.",
        ),

        note(
            "<p>Tout ce qui suit est une description de l'existant. Les chiffres"
            " sont arrondis et liés à leur source ; les textes sont cités par leur"
            " numéro et leur date. Notre proposition commence"
            " <a href=\"programme.html\">ailleurs</a>, et n'est jamais mêlée à un"
            " paragraphe de constat.</p>",
            genre="resume",
        ),

        plan((
            ("moyens", "Les moyens"),
            ("europe", "La comparaison européenne"),
            ("delais", "Les délais"),
            ("droit", "Ce que la loi a fait depuis 2019"),
            ("confiance", "La confiance"),
        )),

        section(
            "Les moyens",
            "".join([
                fiches("budget", "part_pib", "magistrats", "aide_juridictionnelle"),
                "<p>Le budget de la mission « Justice » couvre trois mondes très"
                " différents : les juridictions, l'administration pénitentiaire —"
                " qui en absorbe à elle seule une part considérable — et la"
                " protection judiciaire de la jeunesse. La loi de programmation du"
                " 20 novembre 2023 prévoit de le porter à " + valeur("budget_cible")
                + " en 2027, avec " + valeur("recrutements") + " et 1 800 greffiers"
                " recrutés sur la période. Le projet de budget pour 2027 s'établit à"
                " " + valeur("budget") + " : sur les crédits, la trajectoire est"
                " tenue, et même dépassée.</p>",
                note(
                    "<p><strong>Un mot sur le périmètre, parce qu'il décide de"
                    " tout.</strong> Les montants cités ici s'entendent"
                    " <em>hors</em> contribution au compte d'affectation spéciale"
                    " « Pensions ». Pensions comprises, la même mission pèse"
                    " 13,4 Md€ — soit près de 2,5 Md€ de plus pour exactement la"
                    " même justice. Les deux chiffres sont exacts ; les confondre"
                    " est la manière la plus simple de faire dire à un budget ce"
                    " qu'on veut. La part de PIB ci-dessus rapporte le budget hors"
                    " pensions au produit intérieur brut de la France, soit"
                    " " + valeur("pib") + " en 2025.</p>",
                    genre="vigilance",
                ),
                "<p>Deux réserves s'imposent en revanche sur les effectifs. D'abord,"
                " atteindre la cible de 2027 ne suffit pas à rejoindre l'Europe :"
                " la loi prévoit 1 500 magistrats de plus en cinq ans, quand il en"
                " manque plus de 10 000 pour atteindre la médiane. Ensuite, un magistrat recruté"
                " aujourd'hui juge dans trois ans — le délai de formation à l'École"
                " nationale de la magistrature est incompressible, et aucune loi de"
                " finances ne le raccourcit.</p>",
            ]),
            ancre="moyens",
        ),

        section(
            "La comparaison européenne",
            "".join([
                "<p>La CEPEJ, organe du Conseil de l'Europe, compte les magistrats"
                " des États membres sur des définitions communes. C'est la seule"
                " comparaison qui vaille : elle ne compare pas des budgets"
                " nationaux, mais des effectifs rapportés à la population.</p>",
                barres(
                    (
                        ("France", 11.8, "11,8", True),
                        ("Médiane du Conseil de l'Europe", 18.4, "18,4", False),
                        ("Allemagne", 25.1, "25,1", False),
                    ),
                    legende="Juges professionnels pour 100 000 habitants. Source :"
                            " CEPEJ, rapport d'évaluation des systèmes judiciaires"
                            " européens, édition 2026.",
                ),
                barres(
                    (
                        ("France", 3.4, "3,4", True),
                        ("Médiane du Conseil de l'Europe", 11.8, "11,8", False),
                    ),
                    legende="Procureurs pour 100 000 habitants. Source : CEPEJ,"
                            " édition 2026. L'écart est ici bien plus large que pour"
                            " les juges, et il porte sur la fonction qui décide des"
                            " suites données à une plainte.",
                ),
                note(
                    "<p><strong>Une comparaison n'est pas un verdict.</strong> Les"
                    " systèmes judiciaires ne se superposent pas : l'Allemagne confie"
                    " au juge des tâches que la France confie au notaire, à l'huissier"
                    " ou au greffe, et les juges consulaires et prud'homaux français —"
                    " non professionnels — ne sont pas comptés dans ces barres. Ces"
                    " écarts expliquent une partie de la différence. Ils n'expliquent"
                    " pas qu'elle atteigne un facteur trois sur les procureurs.</p>",
                    genre="vigilance",
                ),
            ]),
            ancre="europe",
        ),

        section(
            "Les délais",
            "".join([
                fiches("delai_civil", "delai_appel", "delai_prudhommes",
                       "delai_instruction"),
                "<p>Ces moyennes additionnent des contentieux sans rapport, du référé"
                " à la succession disputée, et celle de première instance laisse de"
                " côté les divorces. Elles disent pourtant quelque chose de simple :"
                " le délai moyen de première instance et celui d'appel, mis bout à"
                " bout, approchent <strong class=\"cle-texte\">deux ans</strong>. Et"
                " la moyenne cache l'essentiel, qui est la dispersion : la moitié des"
                " affaires se règle en moins de cinq mois, mais un quart en demande"
                " près de neuf ou davantage, et un quart des appels dépasse vingt et"
                " un mois.</p>",
                note(
                    "<p><strong>Correction.</strong> Une version antérieure de cette"
                    " page donnait quatorze mois en moyenne pour une affaire civile"
                    " en première instance. Les « Références statistiques Justice »"
                    " donnent 7,9 mois en 2024, hors divorces : nous n'avons pas"
                    " retrouvé la source du premier chiffre, et nous l'avons"
                    " retiré.</p>",
                    genre="vigilance",
                ),
                carte(
                    "<h3>Ce que le droit prévoit déjà</h3>"
                    "<p>L'article L. 141-1 du code de l'organisation judiciaire rend"
                    " l'État responsable du « fonctionnement défectueux du service de"
                    " la justice », et le délai déraisonnable en fait partie : des"
                    " justiciables obtiennent régulièrement une indemnisation à ce"
                    " titre. Mais il faut engager un second procès, contre l'État, et y"
                    " démontrer une faute lourde ou un déni de justice, pour une"
                    " indemnité souvent modeste. Le droit existe ; il est difficile à"
                    " exercer.</p>"
                ),
            ]),
            ancre="delais",
        ),

        section(
            "Ce que la loi a fait depuis 2019",
            "".join([
                "<p>Six textes structurent la justice telle qu'elle fonctionne"
                " aujourd'hui. Les citer ensemble montre la cadence : quatre"
                " réformes en sept ans, chacune avant que la précédente ait pu être"
                " évaluée.</p>",
                encadre(
                    "<h3>Les six textes qui font le droit en vigueur</h3>"
                    "<dl class=\"gloses\">"
                    "<dt>Loi n° 2019-222 du 23 mars 2019, de programmation 2018-2022"
                    " et de réforme pour la justice</dt>"
                    "<dd>Fusion du tribunal d'instance et du tribunal de grande"
                    " instance en tribunal judiciaire ; refonte de l'échelle des"
                    " peines — le « bloc peines » — avec interdiction de principe des"
                    " peines d'emprisonnement ferme de moins d'un mois ; nouvelles"
                    " règles de publication en ligne des décisions de justice, dont"
                    " l'interdiction de profiler les magistrats.</dd>"
                    "<dt>Code de la justice pénale des mineurs, en vigueur depuis le"
                    " 30 septembre 2021</dt>"
                    "<dd>Remplace l'ordonnance du 2 février 1945. Procédure en deux"
                    " temps : la culpabilité est jugée d'abord, la sanction quelques"
                    " mois plus tard, après une période de mise à l'épreuve"
                    " éducative.</dd>"
                    "<dt>Loi n° 2021-1729 du 22 décembre 2021 pour la confiance dans"
                    " l'institution judiciaire</dt>"
                    "<dd>Enregistrement et diffusion d'audiences, encadrement du"
                    " secret de l'enquête, généralisation des cours criminelles"
                    " départementales — qui jugent les crimes punis de quinze à vingt"
                    " ans sans jury populaire —, refonte des réductions de peine.</dd>"
                    "<dt>États généraux de la justice, rapport de juillet 2022</dt>"
                    "<dd>Le comité présidé par Jean-Marc Sauvé conclut à un état de"
                    " « délabrement » et recommande un effort budgétaire pluriannuel"
                    " massif. C'est le diagnostic officiel le plus sévère jamais rendu"
                    " sur l'institution, et il est rendu par elle-même.</dd>"
                    "<dt>Lois du 20 novembre 2023, organique n° 2023-1058 et ordinaire"
                    " n° 2023-1059</dt>"
                    "<dd>Programmation budgétaire 2023-2027, nouvelles voies de"
                    " recrutement des magistrats, création à titre expérimental des"
                    " tribunaux des activités économiques, simplification de la"
                    " procédure civile.</dd>"
                    "<dt>Loi n° 2025-532 du 13 juin 2025 visant à sortir la France"
                    " du piège du narcotrafic</dt>"
                    "<dd>Création d'un parquet national anticriminalité organisée,"
                    " d'un régime de détention renforcé, et du « dossier coffre » —"
                    " la possibilité de ne pas verser au dossier de la procédure"
                    " certains éléments relatifs aux techniques spéciales d'enquête."
                    " Le Conseil constitutionnel, par sa décision n° 2025-885 DC du"
                    " 12 juin 2025, a censuré six articles et assorti le dossier"
                    " coffre de réserves, dont celle qu'aucune condamnation ne peut"
                    " reposer sur les seuls éléments qu'il contient. C'est le texte"
                    " pénal le plus important depuis 2019.</dd>"
                    "</dl>"
                ),
                "<p>S'y ajoute ce qui ne passe pas par la loi : la politique pénale"
                " est conduite par circulaires du garde des Sceaux, en application de"
                " l'article 30 du code de procédure pénale, qui autorise les"
                " instructions générales et interdit depuis 2013 les instructions"
                " individuelles dans les affaires en cours.</p>",
            ]),
            ancre="droit",
        ),

        section(
            "La confiance",
            "".join([
                fiches("confiance", "recidive_1an", "reponse_penale",
                       "classement_auteur"),
                "<p>Ces quatre chiffres se lisent ensemble. Près de neuf affaires"
                " poursuivables sur dix reçoivent une réponse pénale — le taux est"
                " élevé, et il est sincère. Mais il ne porte que sur les affaires où"
                " un auteur a été identifié, c'est-à-dire une minorité des plaintes"
                " déposées. Pour la victime d'un cambriolage dont l'auteur n'a jamais"
                " été retrouvé, un taux de réponse pénale de 88 % décrit un monde"
                " qu'elle ne reconnaît pas.</p>",
                "<p>Quant à la récidive, elle est mesurée, et publiée chaque"
                " année : " + valeur("recidive_1an") + " des personnes sorties de"
                " prison en 2021 ont été condamnées à nouveau pour une infraction"
                " commise dans l'année, et " + valeur("recidive") + " de celles"
                " sorties en 2017 l'ont été dans les cinq ans. Ce qui manque est"
                " ailleurs : aucun taux n'est publié <strong>par"
                " établissement</strong>, et les taux bruts ne disent pas ce qui,"
                " dans une peine ou un aménagement, fait baisser la"
                " récidive.</p>",
                note(
                    "<p><strong>Correction.</strong> Nous nous sommes trompés deux fois"
                    " ici. Nous avons d'abord écrit que la récidive n'était plus"
                    " mesurée depuis 2011, puis que le suivi à cinq ans n'avait"
                    " jamais été reconduit. Les deux affirmations étaient fausses :"
                    " le service statistique du ministère publie une série annuelle"
                    " à un an, et il a publié un taux à cinq ans en décembre 2024,"
                    " puis en avril 2026. La mesure 12 a changé d'objet en"
                    " conséquence. Nous laissons la trace de l'erreur plutôt que de"
                    " la faire disparaître.</p>",
                    genre="vigilance",
                ),
            ]),
            ancre="confiance",
        ),

        suite("La justice pénale", "penale.html"),
    ])
