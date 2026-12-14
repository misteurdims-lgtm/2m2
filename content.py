# Contenu du site 2 m². Pour ajouter un guide : copier un bloc de GUIDES, changer le slug et le texte, puis lancer build.py.

SITE = {
    "name": "2 m²",
    "tagline": "La salle de sport qui tient chez toi",
    "description": "Le guide du matériel pour s'entraîner chez soi dans un petit espace : emprise au sol, rangement, critères de choix et programmes.",
    "base_url": "https://2m2sport.fr",
    "amazon_tag": "deuxm2-21",                # à remplacer par ton identifiant Amazon Partenaires
    "google_verif": "",                          # code de vérification Google Search Console
    "bing_verif": "A4175F93088D15A445960A9478274A40",
    "goatcounter": "2m2sport",                           # code GoatCounter (statistiques sans cookie), vide = désactivé
}

PRODUCTS = [
    {"icon": "tapis", "tier": "Essentiel", "pair": "rouleau", "name": "Un tapis de sol", "start": True, "budget": "€", "compare": "un tapis de bain un peu long",
     "w": 183, "d": 61, "storage": "Roulé dans un coin",
     "why": "Ta base : plus confortable pour les genoux, et il protège le sol. C'est ton coin sport.",
     "query": "tapis de sol fitness épais 15 mm", "asin": "B07SBQJD96", "label": "Le plus épais (15 mm)", "alt": {"asin": "B01CC9P1UA", "pick": "Tapis PROIRON", "label": "Plus dense, idéal pour le cardio"}, "pick": "Tapis ROMIX 15 mm, 180 × 61 cm", "guide": "salle-de-sport-petit-appartement"},
    {"icon": "elastiques", "tier": "Essentiel", "pair": "barre", "name": "Des élastiques", "start": True, "budget": "€", "compare": "une boîte à chaussures",
     "w": 30, "d": 20, "storage": "Dans un tiroir",
     "why": "Le meilleur achat pour commencer : pas cher, et ils servent pour tout le corps.",
     "query": "élastiques de résistance musculation lot", "asin": "B09CTVQWK8", "label": "Bandes simples, petit prix", "alt": {"asin": "B0D1DV9NHZ", "pick": "Kit Fokky 5 niveaux", "label": "Avec poignées et ancrage de porte"}, "pick": "Lot de 5 élastiques Fokky", "guide": "elastiques-musculation"},
    {"icon": "halteres", "tier": "Essentiel", "pair": "banc", "name": "Des haltères réglables", "start": True, "budget": "€€", "compare": "une petite valise",
     "w": 45, "d": 40, "storage": "Sous le lit",
     "why": "Les petits poids qu'on règle selon sa force. Une seule paire suffit pour progresser des mois.",
     "query": "haltères réglables", "asin": "B0GL1TPMQ6", "label": "À disques, petit budget", "alt": {"asin": "B0D96Y9W8Y", "pick": "BRAINGAIN 24 kg", "label": "À molette : réglage en quelques secondes"}, "pick": "Kit d'haltères réglables FEIERDUN", "guide": "halteres-reglables"},
    {"icon": "barre", "tier": "Pour progresser", "pair": "elastiques", "name": "Une barre de traction", "budget": "€", "compare": "rien : elle se pose sur une porte",
     "w": 0, "d": 0, "storage": "Reste sur la porte",
     "why": "Pour muscler le dos et les bras. Elle tient sur un cadre de porte, sans percer.",
     "query": "barre de traction porte sans perçage", "asin": "B0C88MN138", "label": "Sur une porte, sans percer", "alt": {"asin": "B0DJSYBQWS", "pick": "Power Tower SPORTSROYALS", "label": "Station traction + dips, posée au sol"}, "pick": "Barre PROIRON sans perçage, 72 à 97 cm", "guide": "barre-traction-sans-percer"},
    {"icon": "kettlebell", "tier": "Pour progresser", "pair": "tapis", "name": "Un kettlebell", "budget": "€", "compare": "un pot de fleurs",
     "w": 22, "d": 22, "storage": "Au pied d'un meuble",
     "why": "Un poids avec une poignée, pour les jambes, les fesses et le cardio en même temps.",
     "query": "kettlebell fonte", "asin": "B076QJY2FN", "label": "Un poids fixe en fonte", "alt": {"asin": "B0F73GBRYR", "pick": "Kettlebell réglable VEVOR", "label": "7 poids en un seul kettlebell"}, "pick": "Kettlebell en fonte Amazon Basics"},
    {"icon": "corde", "tier": "Pour progresser", "pair": "tapis", "name": "Une corde à sauter", "budget": "€", "compare": "rien : elle tient dans une poche",
     "w": 0, "d": 0, "storage": "Dans un tiroir",
     "why": "Le cardio le plus simple qui soit : 10 minutes et tu es essoufflé. Il faut un plafond assez haut.",
     "query": "corde à sauter roulements", "asin": "B08CRVG7BB", "label": "Classique, réglable", "alt": {"asin": "B09D3DGS4T", "pick": "Corde RENPHO sans fil", "label": "Avec compteur, même sous un plafond bas"}, "pick": "Corde à sauter Blukar réglable"},
    {"icon": "rouleau", "tier": "Pour récupérer", "pair": "tapis", "name": "Un rouleau de massage", "budget": "€", "compare": "une bouteille d'eau",
     "w": 33, "d": 14, "storage": "Sur une étagère",
     "why": "Pour détendre les muscles après la séance. Ça fait du bien, surtout au début.",
     "query": "rouleau de massage mousse", "asin": "B00XM2MRGI", "label": "Rouleau en mousse", "alt": {"asin": "B085NTR26K", "pick": "Pistolet de massage RENPHO", "label": "Massage ciblé, plus rapide"}, "pick": "Rouleau en mousse Amazon Basics"},
    {"icon": "banc", "tier": "Pour aller plus loin", "pair": "halteres", "name": "Un banc pliable", "budget": "€€", "compare": "une planche à repasser, une fois plié",
     "w": 125, "d": 50, "storage": "Plié contre un mur",
     "why": "Pour plus tard, quand tu as pris l'habitude. Il ajoute beaucoup d'exercices.",
     "query": "banc de musculation pliable", "asin": "B07S7NRZL4", "label": "Pliable, se range contre un mur", "alt": {"asin": "B0CTMKNWF7", "pick": "Banc Nicepeople", "label": "Réglable sur 8 positions, très robuste"}, "pick": "Banc pliable PASYOU"},
    {"icon": "pot", "tier": "Nutrition (en option)", "pair": "shaker", "name": "De la créatine", "budget": "€", "compare": "un petit pot sur une étagère",
     "w": 0, "d": 0, "storage": "Dans un placard",
     "why": "Le complément le plus étudié en sport. 3 g par jour, pour les efforts courts et intenses comme la musculation.",
     "query": "créatine monohydrate pure", "asin": "B00T7L20EC", "label": "La plus connue", "alt": {"asin": "B0CHMY9TRG", "pick": "Créatine Creapure NUTRI&CO", "label": "Creapure, marque française"}, "pick": "Créatine micronisée Optimum Nutrition", "guide": "creatine-proteines-complements"},
    {"icon": "shaker", "tier": "Nutrition (en option)", "pair": "pot", "name": "Des protéines en poudre", "budget": "€€", "compare": "un pot sur une étagère",
     "w": 0, "d": 0, "storage": "Dans un placard",
     "why": "Pratique pour atteindre ses besoins en protéines quand on se muscle, sans cuisiner plus.",
     "query": "protéine whey", "asin": "B0057DVWYI", "cheap": 2, "label": "Notre préférée", "alt": {"asin": "B00HF63AYA", "pick": "Bulk Pure Whey", "label": "L'alternative, même format"}, "pick": "ESN Designer Whey", "guide": "creatine-proteines-complements"},
]

GUIDES = [
    {
        "slug": "salle-de-sport-petit-appartement",
        "short": "Salle de sport en petit appartement",
        "kicker": "Bien s'installer",
        "title": "Aménager une salle de sport dans un petit appartement",
        "desc": "Comment s'équiper pour s'entraîner chez soi avec 2 m², sans gêner les voisins ni encombrer le salon : plan, matériel, rangement.",
        "date": "2026-11-19", "minutes": 6,
        "toc": ["Les 2 m² qu'il te faut", "Le matériel, dans l'ordre", "Les voisins et le bruit", "Tout ranger en 2 minutes"],
        "links": {"tapis": "tapis de sol fitness épais 15 mm", "halt": "haltères réglables", "elast": "élastiques de résistance musculation lot"},
        "body": """
<p>Pas besoin d'une pièce dédiée. Une zone libre de <strong>2 mètres sur 1 mètre</strong> suffit pour un entraînement complet : c'est la taille d'un tapis de sol, plus un peu de marge pour bouger les bras.</p>
<h2>Les 2 m² qu'il te faut</h2>
<p>Mesure l'espace réellement libre, une fois la table basse poussée ou le fauteuil décalé. Il te faut :</p>
<ul>
<li><strong>200 cm de long</strong> pour t'allonger sur le tapis, bras tendus au-dessus de la tête ;</li>
<li><strong>100 cm de large</strong> pour les pompes, les fentes et le gainage ;</li>
<li><strong>une porte solide</strong> si tu veux ajouter une barre de traction (elle ne prend rien au sol) ;</li>
<li><strong>environ 2,40 m sous plafond</strong> pour la corde à sauter. Sinon, remplace-la par des montées de genoux.</li>
</ul>
<div class="note"><span class="label">Astuce</span>Le couloir est souvent le meilleur endroit : il est long, rarement encombré, et il y a toujours un cadre de porte pour la barre.</div>
<h2>Le matériel, dans l'ordre</h2>
<p>Achète en trois temps. Chaque étape permet déjà de s'entraîner, et tu sauras si tu tiens le rythme avant de dépenser plus.</p>
<div class="tbl"><table>
<tr><th>Étape</th><th>Matériel</th><th>Emprise au sol</th><th>Ce que ça débloque</th></tr>
<tr><td>1</td><td>Tapis + élastiques</td><td>≈ 183 × 61 cm</td><td>Gainage, pompes, tirage, jambes</td></tr>
<tr><td>2</td><td>Haltères réglables</td><td>≈ 45 × 40 cm</td><td>Vraie progression en force</td></tr>
<tr><td>3</td><td>Barre de traction, kettlebell</td><td>≈ 22 × 22 cm</td><td>Dos complet, cardio-force</td></tr>
</table></div>
<div class="buy"><div><strong>Tapis de sol épais (10 à 15 mm)</strong><span>La base de tout : il délimite ta zone et protège le sol.</span></div><a class="btn" href="{{tapis}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Lot d'élastiques de résistance</strong><span>Le meilleur achat pour commencer, à petit prix.</span></div><a class="btn" href="{{elast}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Les voisins et le bruit</h2>
<p>En appartement, le bruit vient surtout des chocs : sauts, haltères qu'on pose trop fort. Trois règles suffisent :</p>
<ul>
<li>pose toujours les poids sur le tapis, jamais directement sur le sol ;</li>
<li>remplace les sauts par des variantes sans impact (squats lents, montées de genoux) aux heures calmes ;</li>
<li>pour la corde à sauter, saute bas, sur l'avant du pied, sur un tapis épais.</li>
</ul>
<h2>Tout ranger en 2 minutes</h2>
<p>Un coin d'entraînement qu'on doit ranger pendant dix minutes finit par ne plus servir. Vise un rangement en deux gestes : le tapis roulé debout dans un angle, et le reste dans une seule caisse ou sous le lit. Les <a href="halteres-reglables.html">haltères réglables</a> sont faits pour ça : une paire au lieu d'une rangée de poids.</p>
<div class="buy"><div><strong>Haltères réglables</strong><span>Une paire remplace tout un rack, rangée sous le lit.</span></div><a class="btn" href="{{halt}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
""",
        "faq": [
            ("Quelle surface faut-il pour faire du sport chez soi ?", "Une zone libre d'environ 2 mètres sur 1 mètre suffit pour un entraînement complet au poids du corps et avec des haltères."),
            ("Comment faire du sport en appartement sans déranger les voisins ?", "Pose les poids sur un tapis épais, évite les sauts aux heures calmes et préfère des variantes sans impact."),
            ("Par quoi commencer pour s'équiper à la maison ?", "Un tapis de sol et un lot d'élastiques. Ensuite des haltères réglables, puis une barre de traction de porte."),
        ],
    },
    {
        "slug": "halteres-reglables",
        "short": "Bien choisir ses haltères réglables",
        "kicker": "Choisir son matériel",
        "title": "Haltères réglables : comment bien les choisir",
        "desc": "À disques ou à sélecteur, quelle plage de poids, quel encombrement : les critères pour choisir des haltères réglables qui dureront.",
        "date": "2026-11-19", "minutes": 5,
        "toc": ["Les deux grandes familles", "Quelle plage de poids", "Les critères qui comptent", "Les erreurs à éviter"],
        "links": {"disques": "dp:B0GL1TPMQ6", "selecteur": "dp:B0D96Y9W8Y"},   # FEIERDUN (disques) / BRAINGAIN 24 kg (sélecteur)
        "body": """
<p>Les haltères réglables sont l'achat le plus rentable pour s'entraîner chez soi : une seule paire remplace une dizaine de paires fixes, et se range sous un lit.</p>
<h2>Les deux grandes familles</h2>
<h3>À disques (avec écrous ou bagues)</h3>
<p>Une barre courte, des disques qu'on ajoute et qu'on bloque. C'est simple, solide et le moins cher. En contrepartie, changer de poids prend une minute, et les disques se rangent à côté.</p>
<div class="buy"><div><strong>Notre choix à disques : FEIERDUN</strong><span>Le meilleur prix, increvable, réglage plus lent.</span></div><a class="btn" href="{{disques}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h3>À sélecteur (molette ou goupille)</h3>
<p>L'haltère reste dans son socle : on tourne une molette ou on déplace une goupille, et on soulève seulement le poids choisi. Le réglage prend quelques secondes, tout tient dans deux socles. C'est nettement plus cher, et le haltère est plus long qu'un modèle classique, ce qui gêne un peu pour certains exercices.</p>
<div class="buy"><div><strong>Notre choix à sélecteur : BRAINGAIN 24 kg</strong><span>Réglage en secondes, rangement net. Plus cher.</span></div><a class="btn" href="{{selecteur}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Quelle plage de poids</h2>
<div class="tbl"><table>
<tr><th>Profil</th><th>Plage par haltère</th><th>Pour quoi</th></tr>
<tr><td>Débutant</td><td>2 à 12 kg</td><td>Épaules, bras, rowing, squats légers</td></tr>
<tr><td>Intermédiaire</td><td>2 à 20 kg</td><td>Tout le corps pendant longtemps</td></tr>
<tr><td>Confirmé</td><td>jusqu'à 30 kg et plus</td><td>Jambes et dos lourds</td></tr>
</table></div>
<p>Dans le doute, prends plus large : on progresse vite les premiers mois, surtout sur les jambes et le dos.</p>
<h2>Les critères qui comptent</h2>
<ul>
<li><strong>Le pas entre deux charges.</strong> Des sauts de 2 à 2,5 kg sont idéaux. Au-delà, la progression sur les petits muscles (épaules, bras) devient difficile.</li>
<li><strong>Le verrouillage.</strong> Les disques ne doivent avoir aucun jeu une fois serrés. C'est une question de sécurité.</li>
<li><strong>La poignée.</strong> Moletée, ni trop épaisse ni trop fine, pour ne pas glisser.</li>
<li><strong>L'encombrement.</strong> Vérifie la longueur de l'haltère et la taille du socle sur la fiche produit, surtout si tu as peu de place.</li>
</ul>
<h2>Les erreurs à éviter</h2>
<ul>
<li>Acheter trop léger : tu devras racheter dans six mois.</li>
<li>Oublier le tapis : un haltère posé trop fort abîme le sol et dérange les voisins (voir <a href="salle-de-sport-petit-appartement.html">notre guide petit appartement</a>).</li>
<li>Négliger la poignée en plastique lisse : ça glisse dès qu'on transpire.</li>
</ul>
""",
        "faq": [
            ("Quel poids d'haltères pour débuter ?", "Une plage de 2 à 12 kg par haltère suffit pour débuter. Une plage de 2 à 20 kg dure beaucoup plus longtemps."),
            ("Haltères réglables ou fixes ?", "Réglables si tu manques de place ou de budget, fixes si tu changes souvent de charge dans la même séance."),
            ("Les haltères à sélecteur sont-ils fiables ?", "Oui s'ils sont bien utilisés : on vérifie le verrouillage avant chaque série et on les repose dans leur socle sans les lâcher."),
        ],
    },
    {
        "slug": "barre-traction-sans-percer",
        "short": "Barre de traction sans percer",
        "kicker": "Choisir son matériel",
        "title": "Barre de traction sans percer : laquelle choisir",
        "desc": "Télescopique ou en appui sur le cadre de porte : comment choisir une barre de traction qui tient sans vis ni trou, et l'installer en sécurité.",
        "date": "2026-11-19", "minutes": 5,
        "toc": ["Les deux types de barres", "Mesurer avant d'acheter", "Installer en sécurité", "Si tu n'arrives pas encore aux tractions"],
        "links": {"cadre": "barre de traction cadre de porte multiprise", "telesco": "barre de traction télescopique porte", "bandes": "élastiques assistance traction"},
        "body": """
<p>La traction est le meilleur exercice pour le dos et les bras, et la barre de porte est le seul équipement qui ne prend <strong>aucune place au sol</strong>. Bonne nouvelle : il existe des modèles qui tiennent sans percer.</p>
<h2>Les deux types de barres</h2>
<h3>La barre en appui sur le cadre de porte</h3>
<p>Elle se pose sur le haut du chambranle et prend appui sur le mur de part et d'autre. Pas de vis : c'est ton poids qui la plaque. Elle se décroche en deux secondes, et elle offre souvent plusieurs prises (larges, serrées, neutres).</p>
<div class="buy"><div><strong>Barre en appui sur le cadre, multiprise</strong><span>Sans vis, se pose et s'enlève en secondes.</span></div><a class="btn" href="{{cadre}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h3>La barre télescopique</h3>
<p>Elle se visse en longueur jusqu'à se bloquer entre les deux montants de l'encadrement. Elle est discrète et peu chère, mais sa tenue dépend de la solidité de ton encadrement et du serrage. Certains modèles fournissent des supports à visser pour plus de sécurité.</p>
<div class="buy"><div><strong>Barre télescopique</strong><span>Discrète et économique, à bien serrer.</span></div><a class="btn" href="{{telesco}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Mesurer avant d'acheter</h2>
<ul>
<li><strong>La largeur intérieure</strong> de l'encadrement : compare-la à la plage indiquée sur la fiche produit.</li>
<li><strong>L'épaisseur du mur</strong> au-dessus de la porte, pour les barres en appui sur le cadre.</li>
<li><strong>La charge maximale</strong> annoncée : prends une bonne marge au-dessus de ton poids.</li>
<li><strong>Le type de cadre</strong> : un chambranle très fin ou décoratif ne supporte pas toujours la pression. Dans le doute, choisis un modèle avec supports de sécurité.</li>
</ul>
<h2>Installer en sécurité</h2>
<p>Teste toujours la barre progressivement : d'abord en tirant vers le bas avec les bras, puis en te suspendant pieds au sol, avant de lever les jambes. Contrôle le serrage d'une barre télescopique avant chaque séance. Les mousses de protection évitent les marques sur la peinture.</p>
<h2>Si tu n'arrives pas encore aux tractions</h2>
<p>C'est le cas de la plupart des débutants. Deux solutions : les tractions négatives (tu montes avec une chaise, tu descends le plus lentement possible) et l'assistance avec une grande bande élastique accrochée à la barre, sous le pied ou le genou.</p>
<div class="buy"><div><strong>Bandes d'assistance pour tractions</strong><span>Plusieurs résistances pour progresser jusqu'à la première traction.</span></div><a class="btn" href="{{bandes}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<p>Plus de détails dans <a href="elastiques-musculation.html">notre guide des élastiques</a>.</p>
""",
        "faq": [
            ("Une barre de traction sans percer est-elle solide ?", "Oui si elle est adaptée à ton encadrement, installée selon la notice et testée progressivement avant chaque séance."),
            ("Est-ce que la barre abîme la porte ?", "Les modèles avec mousses de protection limitent les marques. Évite les chambranles très fins ou fragiles."),
            ("Comment faire sa première traction ?", "Avec des tractions négatives et une bande élastique d'assistance, en réduisant l'aide au fil des semaines."),
        ],
    },
    {
        "slug": "elastiques-musculation",
        "short": "Élastiques de musculation",
        "kicker": "Choisir son matériel",
        "title": "Élastiques de musculation : le guide pour bien débuter",
        "seo_title": "Élastiques de musculation : guide débutant",
        "desc": "Mini-bandes, grandes boucles ou tubes à poignées : quels élastiques choisir, quelle résistance, et quels exercices faire avec.",
        "date": "2026-11-19", "minutes": 5,
        "toc": ["Les trois types d'élastiques", "Choisir la résistance", "5 exercices pour commencer", "Durée de vie et sécurité"],
        "links": {"boucles": "élastique musculation grande boucle lot", "mini": "mini bandes élastiques tissu", "tubes": "élastiques avec poignées ancrage porte"},
        "body": """
<p>Les élastiques sont l'équipement le plus sous-estimé : ils tiennent dans un tiroir, coûtent peu, et permettent de travailler tout le corps. Ils sont aussi parfaits en complément des haltères.</p>
<h2>Les trois types d'élastiques</h2>
<div class="tbl"><table>
<tr><th>Type</th><th>À quoi ça sert</th><th>Pour qui</th></tr>
<tr><td>Grandes boucles (environ 2 m)</td><td>Tirage, développé, assistance aux tractions</td><td>Tout le monde : le plus polyvalent</td></tr>
<tr><td>Mini-bandes</td><td>Fessiers, hanches, échauffement</td><td>En complément</td></tr>
<tr><td>Tubes à poignées</td><td>Mouvements proches des machines de salle</td><td>Ceux qui aiment avoir des poignées</td></tr>
</table></div>
<div class="buy"><div><strong>Lot de grandes boucles</strong><span>Le plus polyvalent, idéal aussi pour les tractions assistées.</span></div><a class="btn" href="{{boucles}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Tubes avec poignées et ancrage de porte</strong><span>Pour reproduire les exercices de salle à la maison.</span></div><a class="btn" href="{{tubes}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Choisir la résistance</h2>
<p>Les fabricants indiquent souvent une résistance en kilos. C'est une équivalence approximative : un élastique résiste de plus en plus à mesure qu'on l'étire. Le plus simple est d'acheter <strong>un lot de 4 à 5 résistances</strong>, du plus léger au plus fort, pour s'adapter à chaque exercice et progresser.</p>
<h2>5 exercices pour commencer</h2>
<ol>
<li><strong>Rowing debout</strong> : élastique accroché à la porte, tire vers le ventre en serrant les omoplates.</li>
<li><strong>Développé épaules</strong> : debout sur l'élastique, pousse au-dessus de la tête.</li>
<li><strong>Squat avec élastique</strong> : élastique sous les pieds et sur les épaules.</li>
<li><strong>Écartés arrière</strong> : bras tendus devant, ouvre en écartant l'élastique.</li>
<li><strong>Pont fessier avec mini-bande</strong> : bande au-dessus des genoux, pousse les genoux vers l'extérieur.</li>
</ol>
<div class="buy"><div><strong>Mini-bandes en tissu</strong><span>Ne roulent pas sur les cuisses, parfaites pour les fessiers.</span></div><a class="btn" href="{{mini}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Durée de vie et sécurité</h2>
<p>Inspecte tes élastiques avant chaque séance. Une petite fissure, une zone blanchie ou collante : on remplace. Range-les à l'abri du soleil et de la chaleur, qui fragilisent le latex. En cas d'allergie au latex, choisis des modèles en tissu.</p>
""",
        "faq": [
            ("Quels élastiques acheter pour débuter ?", "Un lot de grandes boucles avec 4 à 5 résistances : c'est le plus polyvalent, et il sert aussi aux tractions assistées."),
            ("Peut-on prendre du muscle avec des élastiques ?", "Oui, à condition d'augmenter régulièrement la difficulté : résistance plus forte, plus de répétitions ou un tempo plus lent."),
            ("Combien de temps dure un élastique ?", "Souvent plusieurs mois à quelques années selon l'usage. Remplace-le dès qu'il présente une fissure ou une zone abîmée."),
        ],
    },
    {
        "slug": "programme-musculation-maison-debutant",
        "short": "Programme musculation maison débutant",
        "kicker": "S'entraîner",
        "title": "Programme de musculation à la maison pour débutant",
        "desc": "Trois séances de 40 minutes par semaine avec un tapis, des élastiques et des haltères : le programme complet, et comment progresser.",
        "date": "2026-11-19", "minutes": 6,
        "toc": ["Le principe", "Les trois séances", "Comment progresser", "Échauffement et récupération", "Et côté alimentation ?"],
        "links": {"halt": "haltères réglables", "elast": "élastiques de résistance musculation lot", "kb": "kettlebell fonte", "crea": "créatine monohydrate pure", "whey": "protéine whey"},
        "body": """
<p>Trois séances par semaine, environ 40 minutes chacune, avec le matériel du kit 2 m². C'est assez pour progresser nettement pendant plusieurs mois, et assez court pour tenir sur la durée.</p>
<h2>Le principe</h2>
<p>On alterne haut du corps, bas du corps et corps entier, avec au moins un jour de repos entre deux séances (par exemple lundi, mercredi, vendredi). Repos de 60 à 90 secondes entre les séries.</p>
<h2>Les trois séances</h2>
<div class="tbl"><table>
<tr><th>Séance</th><th>Exercices</th><th>Séries × répétitions</th><th>Matériel</th></tr>
<tr><td>A · Haut du corps</td><td>Pompes, rowing haltère, développé épaules, tirage élastique, gainage</td><td>3 × 8 à 12</td><td>Haltères, élastiques, tapis</td></tr>
<tr><td>B · Bas du corps</td><td>Squat gobelet, fentes, soulevé de terre jambes tendues, pont fessier</td><td>3 × 10 à 15</td><td>Haltère ou kettlebell</td></tr>
<tr><td>C · Corps entier</td><td>Tractions ou tirage élastique, swing kettlebell, pompes, gainage latéral</td><td>4 tours</td><td>Barre, kettlebell</td></tr>
</table></div>
<div class="buy"><div><strong>Haltères réglables</strong><span>Indispensables pour les séances A et B.</span></div><a class="btn" href="{{halt}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Comment progresser</h2>
<p>Utilise la <strong>double progression</strong> : garde le même poids jusqu'à réussir le haut de la fourchette (par exemple 3 séries de 12) avec une bonne technique. À ce moment-là, augmente un peu la charge et repars du bas de la fourchette.</p>
<p>Note tes charges et tes répétitions après chaque séance. Un simple carnet ou une appli suffit : c'est ce qui permet de voir les progrès et de rester motivé.</p>
<div class="note"><span class="label">Bon à savoir</span>La technique passe avant la charge. Si le mouvement se dégrade sur les dernières répétitions, garde le même poids à la séance suivante.</div>
<h2>Échauffement et récupération</h2>
<p>Commence chaque séance par 5 minutes d'échauffement : rotations des épaules et des hanches, squats sans poids, une série légère du premier exercice. Termine par quelques minutes de mobilité ou de rouleau de massage.</p>
<div class="buy"><div><strong>Lot d'élastiques</strong><span>Pour le tirage et l'échauffement des épaules.</span></div><a class="btn" href="{{elast}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Kettlebell</strong><span>Pour le squat gobelet et le swing de la séance C.</span></div><a class="btn" href="{{kb}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Et côté alimentation ?</h2>
<p>Pour progresser, l'entraînement ne suffit pas : il faut aussi assez de protéines et de sommeil. Deux compléments sont validés par les experts pour la musculation : <strong>la créatine</strong> (3 g par jour) et <strong>les protéines en poudre</strong>, pratiques pour atteindre ses besoins. On explique tout, avec les précautions, dans <a href="creatine-proteines-complements.html">notre guide créatine et protéines</a>.</p>
<div class="buy"><div><strong>Créatine monohydrate</strong><span>Le complément le plus étudié pour les efforts courts et intenses.</span></div><a class="btn" href="{{crea}}" rel="sponsored nofollow noopener" target="_blank">Voir le prix du jour</a></div>
<div class="buy"><div><strong>Protéine whey</strong><span>Un shaker après la séance pour atteindre tes besoins en protéines.</span></div><a class="btn" href="{{whey}}" rel="sponsored nofollow noopener" target="_blank">Voir le prix du jour</a></div>
<p>Ces conseils sont généraux. En cas de douleur, de blessure ou de problème de santé, demande l'avis d'un médecin avant de commencer, et avant de prendre un complément.</p>
""",
        "faq": [
            ("Combien de séances par semaine pour débuter la musculation ?", "Trois séances par semaine, avec un jour de repos entre chaque, suffisent pour progresser au début."),
            ("Peut-on prendre du muscle à la maison ?", "Oui, avec des haltères et des élastiques et en augmentant progressivement la difficulté."),
            ("Combien de temps avant de voir des résultats ?", "Les gains de force arrivent souvent en quelques semaines. Les changements visibles prennent généralement plusieurs mois de régularité."),
        ],
    },
    {
        "slug": "creatine-proteines-complements",
        "short": "Créatine et protéines",
        "kicker": "Nutrition",
        "title": "Créatine et protéines : les 2 compléments validés par la science",
        "seo_title": "Créatine et protéines : ce que dit la science",
        "desc": "Ce que disent vraiment les experts sur la créatine et les protéines en poudre, comment les prendre, et les compléments à éviter.",
        "date": "2026-11-19", "minutes": 6,
        "toc": ["La créatine", "Les protéines", "Les compléments à éviter", "Qui doit demander l'avis d'un médecin"],
        "links": {"crea": "créatine monohydrate pure", "whey": "protéine whey", "vegan": "protéine végétale poudre", "shaker": "shaker protéine"},
        "body": """
<p>Les compléments ne remplacent ni l'entraînement ni une alimentation équilibrée. Mais deux d'entre eux sont solidement étudiés et utiles quand on fait de la musculation : <strong>la créatine</strong> et <strong>les protéines en poudre</strong>. Le reste est souvent du marketing.</p>
<h2>La créatine</h2>
<p>C'est le complément le plus étudié du sport. En Europe, une seule allégation est autorisée : la créatine augmente les performances physiques lors de séries successives d'exercices très intenses et de courte durée, pour un apport de <strong>3 g par jour</strong>. Elle ne vaut que pour les adultes qui font des efforts intenses, comme la musculation (<a href="https://www.vidal.fr/parapharmacie/complements-alimentaires/creatine.html" rel="noopener" target="_blank">Vidal</a>).</p>
<p>Côté sécurité, la Société internationale de nutrition sportive (ISSN) a passé en revue les études en 2017 : la supplémentation, à court et à long terme, est jugée sûre et bien tolérée chez les personnes en bonne santé (<a href="https://read.qxmd.com/read/28615996/international-society-of-sports-nutrition-position-stand-safety-and-efficacy-of-creatine-supplementation-in-exercise-sport-and-medicine" rel="noopener" target="_blank">ISSN, 2017</a>).</p>
<h3>Comment la prendre</h3>
<ul>
<li><strong>3 g par jour</strong>, tous les jours, même les jours sans séance. La régularité compte plus que l'heure.</li>
<li>Dans un verre d'eau ou un shaker. Pas besoin de « phase de charge ».</li>
<li>Une légère prise de poids peut arriver au début : c'est de l'eau stockée dans les muscles.</li>
<li>Choisis de la <strong>créatine monohydrate</strong> pure : c'est la forme la plus étudiée.</li>
</ul>
<div class="buy"><div><strong>Créatine monohydrate</strong><span>Pure, sans additif. Un pot dure plusieurs mois à 3 g par jour.</span></div><a class="btn" href="{{crea}}" rel="sponsored nofollow noopener" target="_blank">Voir le prix du jour</a></div>
<h2>Les protéines</h2>
<p>Quand on se muscle, on a besoin de plus de protéines. Selon l'ISSN, un apport de <strong>1,4 à 2,0 g de protéines par kilo de poids de corps et par jour</strong> suffit à la plupart des personnes qui s'entraînent pour construire et garder leur muscle (<a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5477153/" rel="noopener" target="_blank">ISSN, 2017</a>). Pour une personne de 70 kg, cela fait environ 100 à 140 g par jour.</p>
<p>L'alimentation peut suffire (viande, poisson, œufs, laitages, légumineuses). La poudre est simplement <strong>pratique</strong> : un shaker après la séance ou au petit-déjeuner, et l'objectif est plus facile à atteindre.</p>
<div class="buy"><div><strong>Protéine whey</strong><span>Issue du lait, se mélange facilement à l'eau ou au lait.</span></div><a class="btn" href="{{whey}}" rel="sponsored nofollow noopener" target="_blank">Voir le prix du jour</a></div>
<div class="buy"><div><strong>Protéine végétale</strong><span>Sans lactose, pour les végétariens ou les estomacs sensibles.</span></div><a class="btn" href="{{vegan}}" rel="sponsored nofollow noopener" target="_blank">Voir le prix du jour</a></div>
<div class="buy"><div><strong>Un shaker</strong><span>Pour la créatine et les protéines, sans grumeaux.</span></div><a class="btn" href="{{shaker}}" rel="sponsored nofollow noopener" target="_blank">Voir le prix du jour</a></div>
<h2>Les compléments à éviter</h2>
<p>L'Anses, l'agence française de sécurité sanitaire, met en garde contre les compléments vendus pour « prendre du muscle » ou « brûler les graisses ». Entre 2016 et février 2024, elle a recensé 154 cas d'effets indésirables, dont 18 très graves (<a href="https://www.anses.fr/fr/content/complements-alimentaires-et-aliments-enrichis-pour-sportifs-des-consommations-risque" rel="noopener" target="_blank">Anses</a>). Évite donc :</p>
<ul>
<li>les « brûleurs de graisse » et les produits minceur miracles ;</li>
<li>les boosters riches en caféine avant ou pendant le sport : l'Anses les déconseille ;</li>
<li>le cumul de plusieurs compléments, ou leur association avec des médicaments.</li>
</ul>
<div class="note"><span class="label">Bon réflexe</span>Préfère les produits qui affichent la norme AFNOR NF V 94-001, un repère de sécurité recommandé par l'Anses pour les sportifs.</div>
<h2>Qui doit demander l'avis d'un médecin</h2>
<p>Parle à ton médecin ou à ton pharmacien avant de prendre un complément si tu as moins de 18 ans, si tu es enceinte ou allaitante, si tu as un problème de reins, de foie ou de cœur, ou si tu prends un traitement. Ces conseils sont généraux et ne remplacent pas un avis médical.</p>
""",
        "faq": [
            ("La créatine est-elle dangereuse ?", "Chez l'adulte en bonne santé, la créatine est jugée sûre et bien tolérée par la Société internationale de nutrition sportive. Demande un avis médical en cas de problème rénal, de grossesse ou de traitement."),
            ("Combien de créatine par jour ?", "3 g par jour, c'est la dose retenue par l'allégation européenne pour les efforts courts et intenses."),
            ("Les protéines en poudre sont-elles obligatoires ?", "Non. L'alimentation peut couvrir les besoins. La poudre est simplement pratique pour atteindre 1,4 à 2 g de protéines par kilo et par jour."),
        ],
    },

    {
        "slug": "programme-abdos-maison",
        "short": "Programme abdos à la maison",
        "kicker": "S'entraîner",
        "title": "Programme abdos à la maison : 15 minutes, 3 fois par semaine",
        "seo_title": "Programme abdos maison : 15 min, débutant, sans machine",
        "desc": "Un programme abdos simple à faire chez soi, sur un tapis : 5 exercices, 15 minutes, 3 fois par semaine, et comment progresser sans se faire mal au dos.",
        "date": "2026-11-19", "minutes": 5,
        "toc": ["Ce qu'il faut savoir avant", "Les 5 exercices", "Le programme sur 4 semaines", "Les erreurs à éviter"],
        "links": {"tapis": "tapis de sol fitness épais 15 mm", "rouleau": "rouleau de massage mousse"},
        "body": """
<p>Pas besoin de machine ni de salle : un tapis et 15 minutes suffisent pour renforcer ta sangle abdominale. Ce programme vise un ventre plus solide et un dos mieux protégé, pas seulement des « tablettes ».</p>
<h2>Ce qu'il faut savoir avant</h2>
<p>Les abdominaux travaillent surtout pour <strong>stabiliser</strong> le tronc. Les exercices de gainage, où l'on tient une position, sont donc aussi importants que ceux où l'on plie le buste. Et pour voir ses abdos, l'alimentation et l'activité globale comptent davantage que le nombre de crunchs : aucun exercice ne fait perdre du ventre à un endroit précis.</p>
<div class="buy"><div><strong>Un bon tapis</strong><span>Indispensable pour le dos et les coudes au sol.</span></div><a class="btn" href="{{tapis}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Les 5 exercices</h2>
<div class="tbl"><table>
<tr><th>Exercice</th><th>Ce qu'il travaille</th><th>Comment</th></tr>
<tr><td>La planche</td><td>Toute la sangle abdominale</td><td>Sur les avant-bras, le corps droit de la tête aux talons, sans creuser le dos.</td></tr>
<tr><td>Le dead bug</td><td>Abdos profonds, coordination</td><td>Sur le dos, bras et jambes en l'air : allonge un bras et la jambe opposée, le bas du dos reste collé au sol.</td></tr>
<tr><td>La planche latérale</td><td>Obliques, taille</td><td>Sur un avant-bras, le corps de profil, les hanches hautes. Genoux au sol pour débuter.</td></tr>
<tr><td>Le crunch</td><td>Grand droit (les « tablettes »)</td><td>Décolle seulement les épaules, en soufflant. Le menton ne touche pas la poitrine.</td></tr>
<tr><td>Le relevé de bassin</td><td>Bas du ventre</td><td>Sur le dos, jambes en l'air : décolle doucement les fesses du sol, sans élan.</td></tr>
</table></div>
<h2>Le programme sur 4 semaines</h2>
<p>Fais les 5 exercices à la suite, puis récupère 1 minute : c'est un tour. Trois séances par semaine, avec un jour de repos entre deux.</p>
<div class="tbl"><table>
<tr><th>Semaine</th><th>Travail par exercice</th><th>Tours</th></tr>
<tr><td>1</td><td>20 secondes (ou 8 répétitions)</td><td>2</td></tr>
<tr><td>2</td><td>30 secondes (ou 10 répétitions)</td><td>2</td></tr>
<tr><td>3</td><td>30 secondes (ou 12 répétitions)</td><td>3</td></tr>
<tr><td>4</td><td>40 secondes (ou 15 répétitions)</td><td>3</td></tr>
</table></div>
<p>Ensuite, continue à allonger un peu les temps, ou passe aux versions plus difficiles : planche sur les mains, planche latérale jambes tendues, relevés de jambes suspendu à une barre de traction.</p>
<h2>Les erreurs à éviter</h2>
<ul>
<li><strong>Creuser le bas du dos</strong> pendant la planche ou les relevés : si ça tire dans les lombaires, réduis la durée.</li>
<li><strong>Tirer sur la nuque</strong> pendant le crunch : les mains soutiennent la tête, elles ne la tirent pas.</li>
<li><strong>Faire des abdos tous les jours</strong> : les muscles progressent pendant le repos.</li>
<li><strong>Aller vite</strong> : un mouvement lent et contrôlé travaille bien plus qu'un mouvement avec élan.</li>
</ul>
<p>Après la séance, quelques minutes d'étirements ou de rouleau de massage aident à se détendre.</p>
<div class="buy"><div><strong>Un rouleau de massage</strong><span>Pour détendre le dos et les cuisses après la séance.</span></div><a class="btn" href="{{rouleau}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<p class="small">En cas de douleur au dos, de grossesse ou de problème de santé, demande l'avis d'un professionnel de santé avant de commencer.</p>
""",
        "faq": [
            ("Combien de temps pour voir des résultats avec un programme abdos ?", "On se sent plus gainé après 3 à 4 semaines de séances régulières. Pour voir ses abdominaux, l'alimentation et l'activité physique globale comptent davantage que les exercices eux-mêmes."),
            ("Faut-il faire des abdos tous les jours ?", "Non. Trois séances par semaine, avec un jour de repos entre deux, suffisent et laissent aux muscles le temps de récupérer."),
            ("Les abdos font-ils perdre du ventre ?", "Pas à eux seuls : on ne peut pas perdre de la graisse à un endroit précis. Ils renforcent la sangle abdominale ; la perte de ventre dépend surtout de l'alimentation et de l'activité globale."),
        ],
    },
    {
        "slug": "kettlebell-debutant",
        "short": "Kettlebell pour débutant",
        "kicker": "S'entraîner",
        "title": "Kettlebell pour débutant : quel poids choisir et 6 exercices",
        "seo_title": "Kettlebell débutant : quel poids et 6 exercices à la maison",
        "desc": "Quel poids de kettlebell choisir quand on débute, fixe ou réglable, et 6 exercices simples pour travailler tout le corps à la maison.",
        "date": "2026-11-19", "minutes": 5,
        "toc": ["Pourquoi un kettlebell", "Quel poids choisir", "Fixe ou réglable", "6 exercices pour débuter", "Une séance type"],
        "links": {"kb": "kettlebell fonte", "kbr": "dp:B0F73GBRYR", "tapis": "tapis de sol fitness épais 15 mm"},
        "body": """
<p>Un kettlebell, c'est un poids avec une poignée. Il tient au pied d'un meuble, et il fait travailler tout le corps en même temps : jambes, fessiers, dos, abdos et cardio. C'est l'un des meilleurs objets pour un petit espace.</p>
<h2>Pourquoi un kettlebell</h2>
<p>Sa poignée permet des mouvements que les haltères ne permettent pas, comme le <strong>swing</strong>, un mouvement de balancier très efficace pour les fessiers et le cardio. Avec un seul kettlebell, on peut faire une séance complète en 20 minutes.</p>
<h2>Quel poids choisir</h2>
<p>Le bon poids dépend de l'exercice : on est plus fort pour le swing, qui utilise les hanches, que pour lever le poids au-dessus de la tête. À titre indicatif pour débuter :</p>
<div class="tbl"><table>
<tr><th>Profil</th><th>Pour le swing et le squat</th><th>Pour les bras et les épaules</th></tr>
<tr><td>Débutante</td><td>8 à 12 kg</td><td>4 à 8 kg</td></tr>
<tr><td>Débutant</td><td>12 à 16 kg</td><td>8 à 12 kg</td></tr>
</table></div>
<p>Dans le doute, prends le plus léger des deux : un mouvement propre vaut mieux qu'un poids lourd mal maîtrisé.</p>
<h2>Fixe ou réglable</h2>
<p>Un <strong>kettlebell en fonte</strong> coûte peu et dure toute une vie, mais c'est un seul poids : en progressant, il faudra en racheter un plus lourd. Un <strong>kettlebell réglable</strong> regroupe plusieurs poids en un : plus cher à l'achat, mais il suit tes progrès et prend moins de place qu'une collection.</p>
<div class="buy"><div><strong>Notre choix en fonte : Amazon Basics</strong><span>Simple, solide, poignée large.</span></div><a class="btn" href="{{kb}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Notre choix réglable : VEVOR</strong><span>7 poids en un seul kettlebell.</span></div><a class="btn" href="{{kbr}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>6 exercices pour débuter</h2>
<div class="tbl"><table>
<tr><th>Exercice</th><th>Ce qu'il travaille</th><th>Le point clé</th></tr>
<tr><td>Le soulevé de terre</td><td>Arrière des cuisses, fessiers, dos</td><td>Le dos reste droit, ce sont les hanches qui reculent.</td></tr>
<tr><td>Le squat gobelet</td><td>Cuisses, fessiers</td><td>Le kettlebell contre la poitrine, les talons au sol.</td></tr>
<tr><td>Le swing</td><td>Fessiers, cardio</td><td>Pousse les hanches vers l'avant : les bras ne font que tenir.</td></tr>
<tr><td>Le rowing à un bras</td><td>Dos, biceps</td><td>Une main en appui, tire le kettlebell vers la hanche.</td></tr>
<tr><td>Le développé au-dessus de la tête</td><td>Épaules, triceps</td><td>Abdos serrés, sans cambrer le dos. Prends un poids léger.</td></tr>
<tr><td>Le halo</td><td>Épaules, abdos</td><td>Fais tourner doucement le kettlebell autour de la tête.</td></tr>
</table></div>
<p>Apprends le <strong>soulevé de terre avant le swing</strong> : c'est le même mouvement de hanches, en lent. Quand il est maîtrisé, le swing devient naturel.</p>
<h2>Une séance type</h2>
<p>Après 5 minutes d'échauffement, enchaîne les 6 exercices, 10 répétitions chacun, puis récupère 1 à 2 minutes. Fais 3 tours, 2 à 3 fois par semaine. Pose le kettlebell sur un tapis : il protège le sol et réduit le bruit.</p>
<div class="buy"><div><strong>Un tapis épais</strong><span>Protège le sol et tes voisins du bruit.</span></div><a class="btn" href="{{tapis}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<p class="small">Ces repères sont généraux. En cas de douleur ou de problème de santé, demande l'avis d'un professionnel avant de commencer.</p>
""",
        "faq": [
            ("Quel poids de kettlebell pour débuter ?", "Souvent 8 à 12 kg pour une femme et 12 à 16 kg pour un homme pour le swing et le squat, et plus léger pour les exercices au-dessus de la tête. Dans le doute, choisis le plus léger."),
            ("Kettlebell ou haltères pour débuter ?", "Les deux sont complémentaires. Le kettlebell est idéal pour le swing, les jambes et le cardio ; les haltères réglables pour le haut du corps et les mouvements à deux bras."),
            ("Un kettlebell fait-il du bruit en appartement ?", "Il peut en faire si on le pose brusquement. Un tapis épais dessous et des gestes contrôlés suffisent en général."),
        ],
    },

    {
        "slug": "meilleur-tapis-de-sport",
        "short": "Meilleur tapis de sport",
        "kicker": "Comparatif",
        "title": "Meilleur tapis de sport pour la maison : notre sélection 2026",
        "seo_title": "Meilleur tapis de sport 2026 : comparatif pour la maison",
        "desc": "Quel tapis de sport choisir pour s'entraîner chez soi ? Épaisseur, matière, taille : nos 3 modèles préférés et comment choisir le bon.",
        "date": "2026-11-19", "minutes": 4,
        "toc": ["Notre sélection en bref", "Comment choisir", "Les 3 modèles en détail", "Nos critères"],
        "links": {"romix": "dp:B07SBQJD96", "proiron": "dp:B01CC9P1UA", "dh": "dp:B0B6W4WDRX"},
        "body": """
<p>Le tapis est le premier achat à faire pour le sport à la maison : il protège tes genoux, ton dos et ton sol. Voici les trois modèles que nous recommandons, selon ce que tu comptes faire dessus.</p>
<h2>Notre sélection en bref</h2>
<div class="tbl"><table>
<tr><th>Modèle</th><th>Pour qui</th><th>Points forts</th><th>À savoir</th></tr>
<tr><td><strong>ROMIX 15 mm</strong></td><td>Abdos, gainage, étirements</td><td>Très épais, doux pour les genoux et le dos</td><td>Moins stable pour sauter</td></tr>
<tr><td><strong>PROIRON</strong></td><td>Cardio, sauts, polyvalent</td><td>Dense, durable, très bien noté</td><td>Un peu plus cher</td></tr>
<tr><td><strong>DH FitLife 1 cm</strong></td><td>Petit budget, usage mixte</td><td>Bon compromis épaisseur et stabilité</td><td>Moins épais que le ROMIX</td></tr>
</table></div>
<h2>Comment choisir</h2>
<ul>
<li><strong>L'épaisseur :</strong> 10 à 15 mm pour le confort au sol (abdos, gainage, étirements). Plus fin et plus dense si tu sautes beaucoup.</li>
<li><strong>La matière :</strong> la mousse NBR est douce et épaisse ; les mousses plus denses s'écrasent moins et durent plus longtemps.</li>
<li><strong>La taille :</strong> environ 180 × 60 cm convient à la plupart des gens. Plus long si tu mesures plus d'1,85 m.</li>
<li><strong>Le rangement :</strong> un tapis qui s'enroule avec une sangle se range debout dans un coin.</li>
</ul>
<h2>Les 3 modèles en détail</h2>
<div class="buy"><div><strong>ROMIX 15 mm, 180 × 61 cm</strong><span>Le plus confortable : idéal pour le sol, les abdos et les étirements.</span></div><a class="btn" href="{{romix}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>PROIRON</strong><span>Le plus durable : il bouge peu quand tu sautes, parfait pour le cardio.</span></div><a class="btn" href="{{proiron}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>DH FitLife, 183 × 61 × 1 cm</strong><span>Le compromis : assez épais, assez stable, petit prix.</span></div><a class="btn" href="{{dh}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Nos critères</h2>
<p>Nous n'avons pas testé ces tapis nous-mêmes. Nous les avons sélectionnés sur leurs caractéristiques (épaisseur, taille, matière), leur note et le nombre d'avis d'acheteurs vérifiés sur Amazon en novembre 2026, et leur adaptation à un petit espace. Les prix changent souvent : vérifie-les au moment d'acheter.</p>
""",
        "faq": [
            ("Quelle épaisseur de tapis pour faire du sport à la maison ?", "Entre 10 et 15 mm pour le travail au sol (abdos, gainage, étirements). Pour sauter, un tapis plus dense est plus stable."),
            ("Un tapis de yoga suffit-il pour la musculation ?", "Pour le yoga oui, mais un tapis de yoga fin (4 à 6 mm) est vite inconfortable pour les abdos et les genoux. Un tapis de 10 à 15 mm est plus adapté."),
        ],
    },
    {
        "slug": "meilleures-halteres-reglables",
        "short": "Meilleures haltères réglables",
        "kicker": "Comparatif",
        "title": "Meilleures haltères réglables : notre sélection 2026",
        "seo_title": "Meilleures haltères réglables 2026 : comparatif et avis",
        "desc": "À disques ou à molette ? Les meilleures haltères réglables pour s'entraîner chez soi selon ton budget et ta place, et comment bien les choisir.",
        "date": "2026-11-19", "minutes": 4,
        "toc": ["Notre sélection en bref", "Disques ou molette ?", "Les modèles en détail", "Nos critères"],
        "links": {"feierdun": "dp:B0GL1TPMQ6", "braingain": "dp:B0D96Y9W8Y", "dh": "dp:B0GVGDYX6W"},
        "body": """
<p>Une paire d'haltères réglables remplace tout un rack de poids, dans la place d'une petite valise. Il en existe deux grandes familles : à disques, et à molette. Voici nos préférées.</p>
<h2>Notre sélection en bref</h2>
<div class="tbl"><table>
<tr><th>Modèle</th><th>Type</th><th>Pour qui</th><th>À savoir</th></tr>
<tr><td><strong>FEIERDUN 5 en 1</strong></td><td>Disques</td><td>Petit budget, débutant</td><td>Changer de poids prend environ une minute</td></tr>
<tr><td><strong>DH FitLife 10 niveaux</strong></td><td>Molette</td><td>Réglage rapide à prix moyen</td><td>Moins d'avis que les autres</td></tr>
<tr><td><strong>BRAINGAIN 24 kg</strong></td><td>Molette</td><td>Pour progresser longtemps</td><td>Le plus cher des trois</td></tr>
</table></div>
<h2>Disques ou molette ?</h2>
<p><strong>À disques :</strong> une barre courte, des disques qu'on ajoute et qu'on bloque. C'est le moins cher et c'est increvable, mais changer de poids prend du temps. <strong>À molette :</strong> l'haltère reste dans son socle, on tourne un bouton et on soulève seulement le poids choisi. Le réglage prend quelques secondes et tout reste rangé, mais c'est plus cher.</p>
<p>Pour débuter, une plage de 2 à 20-24 kg par haltère suffit pour progresser pendant des années.</p>
<h2>Les modèles en détail</h2>
<div class="buy"><div><strong>FEIERDUN, kit 5 en 1</strong><span>Le meilleur prix : disques, et transformable en barre ou en kettlebell selon la version.</span></div><a class="btn" href="{{feierdun}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>DH FitLife, 10 niveaux</strong><span>Le réglage rapide sans viser le haut de gamme.</span></div><a class="btn" href="{{dh}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>BRAINGAIN 24 kg, la paire</strong><span>15 poids en un, réglage en quelques secondes, rangement net.</span></div><a class="btn" href="{{braingain}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Nos critères</h2>
<p>Nous n'avons pas testé ces haltères nous-mêmes. Nous les avons sélectionnées sur leurs caractéristiques (plage de poids, système de réglage, encombrement), leur note et le nombre d'avis d'acheteurs vérifiés sur Amazon en novembre 2026. Vérifie toujours le poids maximum et si l'offre concerne une haltère ou une paire.</p>
""",
        "faq": [
            ("Quel poids d'haltères réglables pour débuter ?", "Une plage d'environ 2 à 20 kg par haltère convient à la plupart des débutants et permet de progresser longtemps."),
            ("Haltères à disques ou à molette ?", "À disques pour le petit budget et la solidité ; à molette pour la rapidité de réglage et le rangement, mais plus cher."),
        ],
    },
    {
        "slug": "meilleure-barre-de-traction",
        "short": "Meilleure barre de traction",
        "kicker": "Comparatif",
        "title": "Meilleure barre de traction : porte ou station, notre sélection 2026",
        "seo_title": "Meilleure barre de traction 2026 : sans percer ou station",
        "desc": "Barre de traction de porte sans percer ou station de traction et dips : nos modèles préférés pour s'entraîner chez soi, et comment choisir.",
        "date": "2026-11-19", "minutes": 4,
        "toc": ["Notre sélection en bref", "Porte ou station ?", "Les modèles en détail", "Nos critères"],
        "links": {"proiron": "dp:B0C88MN138", "sportneer": "dp:B09JC86WNK", "tower": "dp:B0DJSYBQWS"},
        "body": """
<p>La barre de traction est le meilleur outil pour muscler le dos et les bras chez soi. Deux options : une barre qui se pose sur un cadre de porte, ou une station posée au sol qui permet aussi les dips.</p>
<h2>Notre sélection en bref</h2>
<div class="tbl"><table>
<tr><th>Modèle</th><th>Type</th><th>Pour qui</th><th>À savoir</th></tr>
<tr><td><strong>PROIRON 72-97 cm</strong></td><td>Porte, sans perçage</td><td>Location, petit espace</td><td>Mesure ta porte avant</td></tr>
<tr><td><strong>Sportneer 75-94 cm</strong></td><td>Porte, sans vis</td><td>Le plus vendu, petit prix</td><td>Vérifie la largeur du cadre</td></tr>
<tr><td><strong>Power Tower SPORTSROYALS</strong></td><td>Station au sol</td><td>Tractions + dips + abdos</td><td>Il faut un coin libre au sol</td></tr>
</table></div>
<h2>Porte ou station ?</h2>
<p>La <strong>barre de porte</strong> ne prend aucune place et s'enlève en quelques secondes : idéale en appartement. La <strong>station de traction (power tower)</strong> se pose au sol, sans rien fixer : elle ajoute les dips, les relevés de jambes et les pompes inclinées, mais demande un coin dédié.</p>
<p>Avant d'acheter une barre de porte, mesure la largeur intérieure de ton cadre et vérifie qu'il est solide (pas de cloison fine).</p>
<h2>Les modèles en détail</h2>
<div class="buy"><div><strong>PROIRON, 72 à 97 cm, sans perçage</strong><span>Solide et simple, pour la plupart des portes.</span></div><a class="btn" href="{{proiron}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Sportneer, 75 à 94 cm</strong><span>Très répandue, petit prix, sans vis.</span></div><a class="btn" href="{{sportneer}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Power Tower SPORTSROYALS</strong><span>La station complète : tractions, dips, abdos.</span></div><a class="btn" href="{{tower}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Nos critères</h2>
<p>Nous n'avons pas testé ces barres nous-mêmes. Nous les avons sélectionnées sur leurs caractéristiques (largeur, charge maximale annoncée, fixation), leur note et le nombre d'avis d'acheteurs vérifiés sur Amazon en novembre 2026. Respecte toujours la notice d'installation et la charge maximale.</p>
""",
        "faq": [
            ("Une barre de traction sans percer est-elle sûre ?", "Oui si elle est adaptée à la largeur et à la solidité de ton cadre de porte, et installée selon la notice. Teste-la doucement avant la première séance."),
            ("Que faire si je n'arrive pas à faire une traction ?", "Commence par la suspension, puis les tractions en descente lente en t'aidant d'une chaise. Un élastique d'assistance aide aussi."),
        ],
    },
    {
        "slug": "meilleur-kettlebell",
        "short": "Meilleur kettlebell",
        "kicker": "Comparatif",
        "title": "Meilleur kettlebell pour la maison : notre sélection 2026",
        "seo_title": "Meilleur kettlebell 2026 : fonte, néoprène ou réglable",
        "desc": "Fonte, néoprène ou réglable : les meilleurs kettlebells pour s'entraîner chez soi, et quel poids choisir pour débuter.",
        "date": "2026-11-19", "minutes": 4,
        "toc": ["Notre sélection en bref", "Fonte, néoprène ou réglable ?", "Les modèles en détail", "Nos critères"],
        "links": {"basics": "dp:B076QJY2FN", "yes4all": "dp:B0BYP59FLD", "vevor": "dp:B0F73GBRYR"},
        "body": """
<p>Un kettlebell fait travailler tout le corps et tient au pied d'un meuble. Voici nos trois préférés, selon ton budget et ton sol.</p>
<h2>Notre sélection en bref</h2>
<div class="tbl"><table>
<tr><th>Modèle</th><th>Type</th><th>Pour qui</th><th>À savoir</th></tr>
<tr><td><strong>Amazon Basics</strong></td><td>Fonte</td><td>Le classique, très bien noté</td><td>Un seul poids par kettlebell</td></tr>
<tr><td><strong>Yes4All</strong></td><td>Fonte gainée de néoprène</td><td>Protège le sol, moins bruyant</td><td>Revêtement à ménager</td></tr>
<tr><td><strong>VEVOR réglable</strong></td><td>Réglable, 7 niveaux</td><td>Pour progresser sans racheter</td><td>Plus cher, moins d'avis</td></tr>
</table></div>
<h2>Fonte, néoprène ou réglable ?</h2>
<p>La <strong>fonte</strong> est simple et dure toute une vie. Le <strong>néoprène</strong> recouvre la fonte : il protège le sol et fait moins de bruit en appartement. Le <strong>réglable</strong> regroupe plusieurs poids en un : plus cher à l'achat, mais il suit tes progrès. Pour le poids, vois notre guide <a href="kettlebell-debutant.html">kettlebell pour débutant</a>.</p>
<h2>Les modèles en détail</h2>
<div class="buy"><div><strong>Amazon Basics, fonte</strong><span>Poignée large, finition simple, très bien noté.</span></div><a class="btn" href="{{basics}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Yes4All, néoprène</strong><span>Plus doux pour le sol et les voisins.</span></div><a class="btn" href="{{yes4all}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>VEVOR, réglable 7 niveaux</strong><span>Un seul kettlebell pour plusieurs années de progrès.</span></div><a class="btn" href="{{vevor}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Nos critères</h2>
<p>Nous n'avons pas testé ces kettlebells nous-mêmes. Nous les avons sélectionnés sur leurs caractéristiques (matière, poignée, poids disponibles), leur note et le nombre d'avis d'acheteurs vérifiés sur Amazon en novembre 2026. Choisis le poids sur la page du produit avant d'ajouter au panier.</p>
""",
        "faq": [
            ("Kettlebell en fonte ou en néoprène ?", "La fonte est la plus simple et la plus durable ; le néoprène protège le sol et fait moins de bruit, pratique en appartement."),
            ("Un kettlebell réglable vaut-il le coup ?", "Oui si tu veux progresser sans racheter plusieurs poids et gagner de la place. Il coûte plus cher à l'achat."),
        ],
    },
    {
        "slug": "black-friday-sport-maison",
        "short": "Black Friday sport à la maison",
        "kicker": "Bons plans",
        "title": "Black Friday 2026 : s'équiper pour le sport à la maison",
        "seo_title": "Black Friday 2026 sport à la maison : quoi acheter",
        "desc": "Black Friday 2026 : le matériel de sport à la maison à surveiller, dans quel ordre l'acheter, et comment éviter les fausses bonnes affaires.",
        "date": "2026-11-19", "minutes": 3,
        "toc": ["Quoi acheter en priorité", "Les 3 kits complets", "Éviter les fausses promos"],
        "links": {"tapis": "tapis de sol fitness épais 15 mm", "elast": "élastiques de résistance musculation lot", "halt": "haltères réglables"},
        "body": """
<p>Le Black Friday, le 27 novembre 2026, est souvent le meilleur moment de l'année pour s'équiper : beaucoup de matériel de sport passe en promotion sur Amazon pendant la semaine qui l'entoure. Voici comment en profiter sans se tromper.</p>
<h2>Quoi acheter en priorité</h2>
<ol>
<li><strong>Un tapis</strong> : la base pour tout le reste.</li>
<li><strong>Des élastiques</strong> : le meilleur rapport prix-utilité pour travailler tout le corps.</li>
<li><strong>Des haltères réglables</strong> : l'achat le plus cher, donc celui où une promo compte le plus.</li>
<li>Ensuite, selon ta place : barre de traction, kettlebell, corde à sauter.</li>
</ol>
<div class="buy"><div><strong>Haltères réglables</strong><span>L'achat où une promo fait le plus de différence.</span></div><a class="btn" href="{{halt}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Les 3 kits complets</h2>
<p>Pour ne rien oublier, nous avons préparé 3 kits avec tout l'équipement : petit budget, équilibré et haut de gamme. <a href="index.html#materiel">Voir les 3 kits</a> ou <a href="index.html#quiz">faire le quiz en 30 secondes</a>. Tu ajoutes tout au panier en un clic, et tu vois les prix du moment sur Amazon avant de valider.</p>
<h2>Éviter les fausses promos</h2>
<ul>
<li><strong>Compare avec le prix habituel</strong>, pas avec un « prix barré » gonflé.</li>
<li><strong>Regarde les avis</strong> : une grosse remise sur un produit mal noté n'est pas une bonne affaire.</li>
<li><strong>N'achète que ce que tu utiliseras</strong> : commence par les essentiels, tu compléteras ensuite.</li>
</ul>
<div class="buy"><div><strong>Un tapis épais</strong><span>Le premier achat, souvent en promo à cette période.</span></div><a class="btn" href="{{tapis}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
""",
        "faq": [
            ("Quand a lieu le Black Friday 2026 ?", "Le vendredi 27 novembre 2026. Amazon propose généralement des offres pendant toute la semaine autour de cette date."),
            ("Quel matériel de sport acheter pendant le Black Friday ?", "En priorité un tapis, des élastiques et des haltères réglables, puis selon ta place une barre de traction ou un kettlebell."),
        ],
    },
    {
        "slug": "exercices-elastiques-dos",
        "short": "Exercices élastiques pour le dos",
        "kicker": "S'entraîner",
        "title": "Exercices avec élastiques pour le dos : la séance débutant",
        "seo_title": "Exercices élastiques dos : séance débutant",
        "desc": "6 exercices simples avec des élastiques pour renforcer le dos à la maison, une séance de 20 minutes et les erreurs à éviter.",
        "date": "2026-11-23", "minutes": 5,
        "toc": ["Pourquoi les élastiques pour le dos", "Le matériel", "6 exercices pour le dos", "La séance type", "Les erreurs à éviter"],
        "links": {"elast": "élastiques de résistance musculation lot", "kit": "dp:B0D1DV9NHZ", "tapis": "tapis de sol fitness épais 15 mm"},
        "body": """
<p>Le dos travaille toute la journée, mais on l'oublie souvent à l'entraînement. Bonne nouvelle : avec quelques élastiques et une porte, tu peux le renforcer chez toi, sur 2 m², sans machine.</p>
<h2>Pourquoi les élastiques pour le dos</h2>
<p>Les exercices de dos consistent surtout à <strong>tirer</strong> : vers toi, vers le bas, ou en écartant les bras. Sans barre de traction ni machine, c'est difficile à faire avec le seul poids du corps. L'élastique règle ce problème : on l'accroche à une porte ou on le tient sous les pieds, et on tire. La résistance augmente doucement au fil du mouvement, ce qui permet de rester contrôlé.</p>
<h2>Le matériel</h2>
<p>Un lot de plusieurs résistances suffit. Un ancrage de porte est très pratique pour les tirages horizontaux et vers le bas. Un tapis rend les exercices au sol plus confortables.</p>
<div class="buy"><div><strong>Lot d'élastiques de résistance</strong><span>Plusieurs niveaux pour adapter chaque exercice.</span></div><a class="btn" href="{{elast}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<div class="buy"><div><strong>Kit avec poignées et ancrage de porte</strong><span>Pour les tirages, comme sur une machine de salle.</span></div><a class="btn" href="{{kit}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>6 exercices pour le dos</h2>
<ol>
<li><strong>Rowing assis</strong> : assis jambes tendues, élastique autour des pieds. Tire les mains vers le ventre en serrant les omoplates, puis reviens lentement.</li>
<li><strong>Tirage vertical</strong> : élastique accroché en haut de la porte. À genoux, tire les mains vers le haut de la poitrine, coudes vers le bas.</li>
<li><strong>Écartés arrière</strong> : debout, bras tendus devant toi, élastique dans les mains. Écarte les bras en ouvrant la poitrine.</li>
<li><strong>Rowing debout à un bras</strong> : élastique accroché à hauteur du ventre. Tire avec un bras, le buste reste face à la porte.</li>
<li><strong>Face pull</strong> : élastique à hauteur des yeux. Tire vers le visage en écartant les mains, coudes hauts.</li>
<li><strong>Superman au sol</strong> : allongé sur le ventre, sans élastique. Décolle doucement bras et jambes, puis repose.</li>
</ol>
<h2>La séance type</h2>
<p>Environ 20 minutes, deux à trois fois par semaine, avec un jour de repos entre deux séances. Repos de 45 à 60 secondes entre les séries.</p>
<div class="tbl"><table>
<tr><th>Exercice</th><th>Séries × répétitions</th></tr>
<tr><td>Rowing assis</td><td>3 × 12 à 15</td></tr>
<tr><td>Tirage vertical</td><td>3 × 10 à 12</td></tr>
<tr><td>Écartés arrière</td><td>3 × 12 à 15</td></tr>
<tr><td>Face pull</td><td>2 × 12 à 15</td></tr>
<tr><td>Superman au sol</td><td>2 × 8 à 10, lentement</td></tr>
</table></div>
<p>Quand tu réussis toutes les répétitions facilement, passe à l'élastique suivant ou recule d'un pas pour l'étirer davantage. Commence par 5 minutes d'échauffement : rotations des épaules, quelques tirages très légers.</p>
<div class="buy"><div><strong>Un tapis de sol épais</strong><span>Pour le rowing assis et le superman, sans avoir mal aux genoux.</span></div><a class="btn" href="{{tapis}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Les erreurs à éviter</h2>
<ul>
<li><strong>Tirer avec les bras seulement</strong> : pense à rapprocher les omoplates.</li>
<li><strong>Relâcher d'un coup</strong> : le retour doit être aussi contrôlé que l'aller.</li>
<li><strong>Cambrer le bas du dos</strong> : garde le ventre gainé et le buste stable.</li>
<li><strong>Utiliser un élastique abîmé</strong> : vérifie-le avant chaque séance, et vérifie que la porte est bien fermée.</li>
</ul>
<p>Ces conseils sont généraux. En cas de douleur au dos, de blessure ou de problème de santé, demande l'avis d'un médecin ou d'un kinésithérapeute avant de commencer.</p>
""",
        "faq": [
            ("Quel élastique choisir pour muscler le dos ?", "Un lot de plusieurs résistances, idéalement avec un ancrage de porte pour les tirages. Tu pourras ainsi adapter chaque exercice."),
            ("Combien de fois par semaine travailler le dos avec des élastiques ?", "Deux à trois séances par semaine suffisent pour débuter, avec un jour de repos entre deux séances."),
            ("Les élastiques peuvent-ils soulager le mal de dos ?", "Ce guide vise le renforcement général, pas le soin. En cas de douleur, demande d'abord l'avis d'un médecin ou d'un kinésithérapeute."),
        ],
    },
    {
        "slug": "premiere-traction",
        "short": "Réussir sa première traction",
        "kicker": "S'entraîner",
        "title": "Réussir sa première traction : le plan pas à pas",
        "seo_title": "Première traction : le plan débutant",
        "desc": "Suspension, descentes lentes, élastique d'assistance : les étapes simples pour arriver à ta première traction à la maison.",
        "date": "2026-11-30", "minutes": 5,
        "toc": ["Pourquoi c'est difficile au début", "Le matériel", "Les 4 étapes", "La séance type", "Les erreurs à éviter"],
        "links": {"barre": "barre de traction porte sans perçage", "elast": "élastiques de résistance musculation lot"},
        "body": """
<p>La traction impressionne, et beaucoup de débutants pensent qu'elle n'est pas pour eux. En réalité, c'est un exercice qui s'apprend, étape par étape. Avec une barre sur une porte et un peu de patience, tu peux y arriver chez toi, sur 2 m².</p>
<h2>Pourquoi c'est difficile au début</h2>
<p>Pendant une traction, tu soulèves tout ton corps avec le dos et les bras. Au début, ces muscles, et surtout la poigne, n'ont pas l'habitude de ce travail. Rien d'anormal : il suffit de les préparer avec des exercices plus faciles, puis d'augmenter la difficulté petit à petit.</p>
<h2>Le matériel</h2>
<p>Il te faut une barre solide. Une barre qui se pose sur le cadre d'une porte, sans percer, ne prend aucune place au sol. Ajoute une chaise stable pour t'aider à monter, et des élastiques pour l'assistance.</p>
<div class="buy"><div><strong>Barre de traction sans perçage</strong><span>Se pose sur un cadre de porte et s'enlève facilement.</span></div><a class="btn" href="{{barre}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<p>Pour bien la choisir et l'installer, lis <a href="barre-traction-sans-percer.html">notre guide de la barre de traction</a>.</p>
<h2>Les 4 étapes</h2>
<ol>
<li><strong>La suspension</strong> : accroche-toi à la barre, bras tendus, pieds dans le vide ou juste posés sur la chaise. Tiens quelques secondes, puis un peu plus à chaque séance. Ça renforce la poigne et les épaules.</li>
<li><strong>Les omoplates</strong> : suspendu, bras tendus, tire les épaules vers le bas sans plier les coudes, puis relâche doucement. Le mouvement est petit, c'est normal.</li>
<li><strong>La descente lente</strong> : monte en haut de la barre avec l'aide de la chaise, menton au-dessus. Puis descends le plus lentement possible jusqu'aux bras tendus. C'est l'exercice clé.</li>
<li><strong>La traction assistée</strong> : passe une grande bande élastique autour de la barre et place un pied ou un genou dedans. L'élastique t'aide dans la montée. Quand ça devient facile, prends un élastique plus fin.</li>
</ol>
<div class="buy"><div><strong>Lot d'élastiques de résistance</strong><span>Pour l'assistance, choisis de grandes bandes en boucle, avec plusieurs niveaux.</span></div><a class="btn" href="{{elast}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>La séance type</h2>
<p>Environ 15 minutes, deux à trois fois par semaine, avec un jour de repos entre deux séances. Repos d'une à deux minutes entre les séries.</p>
<div class="tbl"><table>
<tr><th>Exercice</th><th>Séries × répétitions</th></tr>
<tr><td>Suspension</td><td>3 × le temps que tu tiens sans forcer</td></tr>
<tr><td>Omoplates</td><td>2 × 6 à 8</td></tr>
<tr><td>Descente lente</td><td>3 × 3 à 5</td></tr>
<tr><td>Traction assistée</td><td>3 × 5 à 8</td></tr>
</table></div>
<p>Avance à ton rythme. Quand tes descentes deviennent longues et contrôlées et que l'élastique le plus fin te suffit, tente une traction sans aide, bien reposé, en début de séance. Commence toujours par 5 minutes d'échauffement : rotations des épaules et des poignets, quelques mouvements légers.</p>
<h2>Les erreurs à éviter</h2>
<ul>
<li><strong>Se balancer</strong> : garde les jambes calmes et le ventre gainé.</li>
<li><strong>Se laisser tomber</strong> : la descente doit toujours rester contrôlée.</li>
<li><strong>Vouloir aller trop vite</strong> : mieux vaut peu de répétitions bien faites que beaucoup de mauvaises.</li>
<li><strong>Oublier de vérifier la barre</strong> : contrôle sa tenue avant chaque séance, et teste-la d'abord pieds au sol.</li>
</ul>
<p>Ces conseils sont généraux. En cas de douleur aux épaules, aux coudes ou au dos, de blessure ou de problème de santé, demande l'avis d'un médecin ou d'un kinésithérapeute avant de commencer.</p>
""",
        "faq": [
            ("Combien de temps faut-il pour réussir sa première traction ?", "Ça dépend de chacun : de ton point de départ, de ta régularité et de ta récupération. L'important est de progresser un peu à chaque séance, sans te comparer."),
            ("Faut-il une barre de traction pour s'entraîner ?", "Oui, pour les suspensions, les descentes lentes et les tractions assistées. Une barre qui se pose sur un cadre de porte, sans percer, suffit pour débuter."),
            ("Quel élastique choisir pour les tractions assistées ?", "Une grande bande en boucle, assez longue pour passer autour de la barre et sous le pied ou le genou. Un lot de plusieurs résistances permet de réduire l'aide au fil des semaines."),
        ],
    },
    {
        "slug": "corde-a-sauter-debutant",
        "short": "Corde à sauter pour débutant",
        "kicker": "S'entraîner",
        "title": "Corde à sauter pour débutant : bien démarrer à la maison",
        "seo_title": "Corde à sauter débutant : le guide simple",
        "desc": "Choisir sa corde, la régler, apprendre le bon geste et suivre une première séance courte à la maison, même dans un petit espace.",
        "date": "2026-12-07", "minutes": 5,
        "toc": ["Pourquoi la corde à sauter", "Choisir et régler sa corde", "Le bon geste", "La séance type", "Les erreurs à éviter"],
        "links": {"corde": "corde à sauter roulements", "sansfil": "dp:B09D3DGS4T", "tapis": "tapis de sol fitness épais 15 mm"},
        "body": """
<p>La corde à sauter tient dans un tiroir, ne coûte pas cher et fait travailler le cardio en quelques minutes. Pour un débutant, c'est un bon moyen de bouger chez soi, sur 2 m². Au début, on se prend souvent les pieds dedans : c'est normal, ça vient vite avec un peu de pratique.</p>
<h2>Pourquoi la corde à sauter</h2>
<p>Sauter à la corde fait monter le rythme cardiaque, travaille les mollets et améliore la coordination entre les bras et les jambes. Une séance peut être très courte, ce qui la rend facile à caser dans une journée chargée. Il faut seulement un peu de place autour de toi et un plafond assez haut.</p>
<h2>Choisir et régler sa corde</h2>
<p>Pour débuter, une corde simple et réglable suffit. Les modèles à roulements tournent de façon plus fluide. Pour la régler, pose un pied au milieu de la corde et remonte les poignées : elles doivent arriver à peu près sous les aisselles. Trop longue, elle traîne au sol ; trop courte, elle accroche les pieds.</p>
<div class="buy"><div><strong>Corde à sauter réglable à roulements</strong><span>Simple, légère, à régler à ta taille.</span></div><a class="btn" href="{{corde}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<p>Si ton plafond est bas, environ 2,40 m ou moins, une corde sans fil est une bonne solution : les poignées lestées imitent le mouvement, sans câble qui touche le plafond ou les meubles.</p>
<div class="buy"><div><strong>Corde sans fil avec compteur</strong><span>Pour sauter même sous un plafond bas.</span></div><a class="btn" href="{{sansfil}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Le bon geste</h2>
<ol>
<li><strong>Les coudes près du corps</strong> : ce sont les poignets qui font tourner la corde, pas les bras entiers.</li>
<li><strong>Des petits sauts</strong> : décolle juste assez pour laisser passer la corde, pas plus.</li>
<li><strong>Sur l'avant du pied</strong> : atterris en douceur, genoux légèrement fléchis, jamais sur les talons.</li>
<li><strong>Le regard devant</strong> : garde le dos droit et regarde loin devant toi, pas tes pieds.</li>
</ol>
<p>Pour apprendre, tu peux d'abord faire tourner la corde d'une seule main sur le côté et sauter en rythme, puis passer aux deux mains.</p>
<h2>La séance type</h2>
<p>Environ 15 minutes, deux à trois fois par semaine, avec un jour de repos entre deux séances. Commence par 5 minutes d'échauffement : marche sur place, rotations des chevilles et des poignets.</p>
<div class="tbl"><table>
<tr><th>Étape</th><th>Durée</th></tr>
<tr><td>Échauffement</td><td>5 minutes</td></tr>
<tr><td>Sauts de base</td><td>6 × 20 à 30 secondes, repos 30 à 60 secondes</td></tr>
<tr><td>Pas de course (alterner les pieds)</td><td>3 × 20 secondes, si tu te sens à l'aise</td></tr>
<tr><td>Retour au calme</td><td>Marche et étirements doux des mollets</td></tr>
</table></div>
<p>Quand ça devient facile, allonge un peu les séries ou raccourcis le repos, une chose à la fois. Écoute tes mollets et tes chevilles : ils ont besoin de temps pour s'habituer.</p>
<div class="buy"><div><strong>Un tapis de sol épais</strong><span>Amortit les sauts et protège le sol, un plus en appartement.</span></div><a class="btn" href="{{tapis}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>Les erreurs à éviter</h2>
<ul>
<li><strong>Sauter trop haut</strong> : c'est plus fatigant et plus dur pour les articulations.</li>
<li><strong>Sauter pieds nus ou sur un sol dur</strong> : mets des baskets et saute sur un tapis.</li>
<li><strong>Vouloir enchaîner trop longtemps</strong> : mieux vaut des séries courtes et régulières.</li>
<li><strong>Oublier l'espace</strong> : vérifie qu'il n'y a ni lampe, ni meuble, ni objet fragile autour de toi, et pense aux voisins du dessous en choisissant tes horaires.</li>
</ul>
<p>Ces conseils sont généraux. En cas de douleur aux chevilles, aux genoux ou au dos, de blessure ou de problème de santé, demande l'avis d'un médecin ou d'un kinésithérapeute avant de commencer.</p>
""",
        "faq": [
            ("Quelle longueur de corde choisir quand on débute ?", "Pose un pied au milieu de la corde : les poignées doivent arriver à peu près sous les aisselles. Une corde réglable permet d'ajuster facilement."),
            ("Peut-on sauter à la corde en appartement ?", "Oui, avec un plafond assez haut, un tapis épais et des chaussures de sport. Sous un plafond bas, une corde sans fil est plus pratique."),
            ("Combien de temps sauter à la corde quand on débute ?", "Commence par des séries courtes, entrecoupées de repos, deux à trois fois par semaine. Allonge les séries petit à petit, à ton rythme."),
        ],
    },
    {
        "slug": "routine-20-minutes-sans-materiel",
        "short": "Routine 20 minutes sans matériel",
        "kicker": "S'entraîner",
        "title": "Routine 20 minutes à la maison sans matériel",
        "seo_title": "Routine 20 minutes sans matériel : débutant",
        "desc": "Une séance complète de 20 minutes, sans aucun matériel, pour bouger tout le corps chez toi sur 2 m², même quand tu débutes.",
        "date": "2026-12-14", "minutes": 5,
        "toc": ["Pourquoi 20 minutes suffisent pour commencer", "Avant de démarrer", "La routine pas à pas", "Comment progresser", "Les erreurs à éviter"],
        "links": {"tapis": "tapis de sol fitness épais 15 mm", "elast": "élastiques de résistance musculation lot"},
        "body": """
<p>Pas de matériel, pas de salle, peu de temps ? Ce n'est pas une raison pour ne rien faire. Avec 20 minutes et un petit coin de ton salon, tu peux faire travailler tout ton corps. Cette routine est pensée pour les débutants : des exercices simples, à faire à ton rythme, sur 2 m².</p>
<h2>Pourquoi 20 minutes suffisent pour commencer</h2>
<p>Quand on débute, le plus important est la régularité. Une séance courte est plus facile à caser dans une journée, et donc plus facile à répéter chaque semaine. Mieux vaut 20 minutes deux ou trois fois par semaine qu'une longue séance de temps en temps. Ton poids de corps suffit largement pour démarrer.</p>
<h2>Avant de démarrer</h2>
<p>Dégage un espace de la taille d'un tapis, sans meuble ni objet fragile autour. Mets des baskets ou reste pieds nus sur un sol qui ne glisse pas. Garde une bouteille d'eau à portée de main. Un tapis de sol n'est pas obligatoire, mais il rend les exercices au sol plus confortables pour les genoux et le dos.</p>
<div class="buy"><div><strong>Un tapis de sol épais</strong><span>Plus confortable au sol, et il se roule dans un coin après la séance.</span></div><a class="btn" href="{{tapis}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<h2>La routine pas à pas</h2>
<p>La séance se fait en trois temps : échauffement, circuit, retour au calme. Pendant le circuit, enchaîne les 5 exercices avec 30 secondes d'effort et 30 secondes de repos, puis fais une pause d'une minute avant le tour suivant.</p>
<div class="tbl"><table>
<tr><th>Étape</th><th>Durée</th></tr>
<tr><td>Échauffement : marche sur place, rotations des épaules, des hanches et des chevilles</td><td>5 minutes</td></tr>
<tr><td>Circuit de 5 exercices</td><td>3 tours, environ 12 minutes</td></tr>
<tr><td>Retour au calme : marche lente et étirements doux</td><td>3 minutes</td></tr>
</table></div>
<p>Les 5 exercices du circuit :</p>
<ol>
<li><strong>Le squat</strong> : pieds écartés à la largeur des épaules, descends comme pour t'asseoir sur une chaise, puis remonte. Garde le dos droit.</li>
<li><strong>Les pompes sur les genoux</strong> : mains un peu plus larges que les épaules, descends lentement la poitrine vers le sol. Trop dur ? Fais-les debout, les mains contre un mur.</li>
<li><strong>Le pont fessier</strong> : allongé sur le dos, genoux pliés, monte le bassin en serrant les fessiers, puis redescends doucement.</li>
<li><strong>La planche</strong> : en appui sur les avant-bras, le corps bien droit de la tête aux pieds. Tiens ce que tu peux, même quelques secondes.</li>
<li><strong>Les montées de genoux</strong> : sur place, monte un genou puis l'autre, à ton rythme. Pour rester discret, marche plutôt que de sauter.</li>
</ol>
<h2>Comment progresser</h2>
<p>Quand la routine devient facile, change une seule chose à la fois : ajoute un quatrième tour, passe à 40 secondes d'effort, ou raccourcis un peu le repos. Tu peux aussi rendre les exercices plus difficiles, par exemple des pompes sur les pieds. Plus tard, quelques élastiques permettent de varier sans prendre de place.</p>
<div class="buy"><div><strong>Lot d'élastiques de résistance</strong><span>Pour aller plus loin, plusieurs niveaux qui tiennent dans un tiroir.</span></div><a class="btn" href="{{elast}}" rel="sponsored nofollow noopener" target="_blank">Voir les prix</a></div>
<p>Pour une suite plus complète, lis <a href="programme-musculation-maison-debutant.html">notre programme de musculation à la maison pour débutant</a>.</p>
<h2>Les erreurs à éviter</h2>
<ul>
<li><strong>Sauter l'échauffement</strong> : ces 5 minutes préparent les articulations et les muscles.</li>
<li><strong>Aller trop vite</strong> : un mouvement lent et propre vaut mieux qu'un mouvement rapide et approximatif.</li>
<li><strong>Bloquer sa respiration</strong> : souffle pendant l'effort, inspire pendant le retour.</li>
<li><strong>Vouloir tout faire chaque jour</strong> : garde au moins un jour de repos entre deux séances au début.</li>
</ul>
<p>Ces conseils sont généraux. En cas de douleur, de blessure ou de problème de santé, demande l'avis d'un médecin ou d'un kinésithérapeute avant de commencer.</p>
""",
        "faq": [
            ("Une routine de 20 minutes sans matériel, c'est suffisant pour débuter ?", "Oui, pour prendre l'habitude de bouger et faire travailler tout le corps. Le plus important au début est d'être régulier, deux à trois fois par semaine."),
            ("Peut-on faire cette routine tous les jours ?", "Au début, garde un jour de repos entre deux séances pour laisser ton corps récupérer. Les jours de repos, une marche ou des étirements doux suffisent."),
            ("Faut-il un tapis pour faire du sport sans matériel ?", "Ce n'est pas obligatoire, mais un tapis rend les exercices au sol plus confortables et protège ton sol. Une serviette épaisse peut dépanner au début."),
        ],
    },
]

# 3 exercices montrés sur chaque fiche matériel (nom, muscles, comment faire)
EXOS = {'tapis': [('La planche (gainage)', 'Abdos, dos', 'En appui sur les avant-bras, le corps bien droit. Tiens 20 secondes, puis allonge petit à petit.'), ('Les pompes sur les genoux', 'Pectoraux, bras', 'Les mains un peu plus larges que les épaules. Descends lentement, la poitrine vers le sol.'), ('Le pont fessier', 'Fessiers, arrière des cuisses', 'Allongé sur le dos, genoux pliés : monte le bassin, serre les fessiers 2 secondes, redescends.')],
    'elastiques': [('Le tirage horizontal', 'Dos', "L'élastique accroché à une porte : tire vers ton ventre en serrant les omoplates."), ('Le squat avec élastique', 'Cuisses, fessiers', "L'élastique sous les pieds, les poignées aux épaules : descends comme pour t'asseoir."), ('Les élévations latérales', 'Épaules', "Un pied sur l'élastique : monte les bras sur les côtés jusqu'aux épaules, sans hausser les épaules.")],
    'halteres': [('Le squat gobelet', 'Cuisses, fessiers', 'Un haltère tenu contre la poitrine : descends en gardant le dos droit, puis remonte.'), ('Le développé au sol', 'Pectoraux, triceps', "Allongé, un haltère dans chaque main : pousse vers le plafond, redescends jusqu'à toucher le sol avec les coudes."), ('Le rowing à un bras', 'Dos, biceps', "Une main et un genou en appui sur une chaise : tire l'haltère vers la hanche.")],
    'barre': [('La suspension', 'Avant-bras, épaules', 'Accroche-toi et reste suspendu 10 à 20 secondes. Le meilleur départ si tu ne fais pas encore de traction.'), ('La traction en descente lente', 'Dos, biceps', "Monte en t'aidant d'une chaise, puis descends le plus lentement possible. C'est comme ça qu'on arrive à sa première traction."), ('Les relevés de genoux', 'Abdos', 'Suspendu, remonte les genoux vers la poitrine sans te balancer. Avec la Power Tower, ajoute les dips pour les triceps.')],
    'kettlebell': [('Le swing', 'Fessiers, cuisses, cardio', "Pousse le bassin vers l'avant pour envoyer le kettlebell à hauteur de poitrine. Ce sont les hanches qui travaillent, pas les bras."), ('Le soulevé de terre', 'Arrière des cuisses, dos', 'Le kettlebell entre les pieds : penche-toi le dos bien droit, attrape-le et redresse-toi.'), ('Le squat gobelet', 'Cuisses, fessiers', 'Le kettlebell tenu par les cornes contre la poitrine : descends, puis remonte.')],
    'corde': [('Les sauts de base', 'Cardio, mollets', 'Petits sauts sur la pointe des pieds, les coudes près du corps. Commence par 30 secondes.'), ('Le pas de course', 'Cardio', "Alterne un pied puis l'autre, comme si tu courais sur place. Moins fatigant pour démarrer."), ('Les intervalles', 'Cardio', "30 secondes de corde, 30 secondes de repos, 8 fois : 8 minutes et c'est fait.")],
    'rouleau': [('Les mollets', 'Récupération', 'Assis, le rouleau sous les mollets : roule doucement de la cheville au genou pendant 1 minute.'), ('Les cuisses', 'Récupération', 'Allongé sur le ventre, le rouleau sous les cuisses : roule lentement de la hanche au genou.'), ('Le haut du dos', 'Récupération', 'Le rouleau sous les omoplates, les mains derrière la tête : roule doucement, jamais sur le bas du dos.')],
    'banc': [('Le développé incliné', 'Haut des pectoraux, épaules', 'Le dossier relevé, un haltère dans chaque main : pousse vers le haut, puis redescends lentement.'), ('La fente bulgare', 'Cuisses, fessiers', 'Un pied posé derrière toi sur le banc : descends sur la jambe avant, puis remonte.'), ('Le rowing appuyé', 'Dos', "Un genou et une main sur le banc : tire l'haltère vers la hanche.")]}

# Ce qu'on travaille avec chaque objet (affiché sur la fiche)
MUSCLES = {'tapis': ['Abdos', 'Gainage', 'Souplesse', 'Fessiers', 'Pectoraux', 'Bras', 'Dos (bas du dos)', 'Équilibre'],
    'elastiques': ['Tout le corps', 'Dos', 'Épaules', 'Pectoraux', 'Biceps', 'Triceps', 'Cuisses', 'Fessiers', 'Mobilité des épaules'],
    'halteres': ['Pectoraux', 'Dos', 'Épaules', 'Biceps', 'Triceps', 'Cuisses', 'Fessiers', 'Mollets'],
    'barre': ['Dos (grand dorsal)', 'Biceps', 'Avant-bras et poigne', 'Abdos', 'Épaules', 'Triceps et pectoraux (dips, avec la Power Tower)'],
    'kettlebell': ['Fessiers', 'Cuisses', 'Arrière des cuisses', 'Dos', 'Abdos', 'Épaules', 'Cardio', 'Poigne'],
    'corde': ['Cardio', 'Mollets', 'Coordination', 'Épaules', 'Endurance', 'Brûle-calories'],
    'rouleau': ['Récupération', 'Souplesse', 'Mollets', 'Cuisses', 'Fessiers', 'Haut du dos'],
    'banc': ['Pectoraux (haut et milieu)', 'Épaules', 'Dos', 'Triceps', 'Cuisses', 'Fessiers', 'Abdos'],
    'pot': ['Force', 'Efforts courts et intenses'],
    'shaker': ['Construction musculaire', 'Récupération']}

# Ce qui change entre les deux modèles proposés (affiché sur les fiches et dans le quiz)
DIFF = {'tapis': 'Le ROMIX est plus épais (15 mm), donc plus doux pour les genoux et le dos. Le PROIRON est plus dense et plus durable : il bouge moins quand tu sautes, mieux pour le cardio.',
    'elastiques': "Le lot simple, ce sont des bandes à enrouler autour des mains ou des pieds : parfait pour débuter. Le kit avec poignées et ancrage de porte se tient comme une machine de salle : beaucoup plus d'exercices possibles, surtout pour le dos et les pectoraux.", 'halteres': "À disques, il faut dévisser et changer les disques pour modifier le poids (environ une minute). À molette, tu tournes un bouton et c'est réglé en quelques secondes, tout reste rangé dans le socle. Plus cher, mais bien plus pratique au quotidien.", 'barre': 'La barre de porte se pose sur un cadre et ne prend aucune place au sol. La Power Tower est une station posée au sol : elle ajoute les dips et les relevés de jambes, mais il faut lui réserver un coin dans la pièce.',
    'kettlebell': "En fonte, c'est un seul poids : quand tu deviens plus fort, il faut en racheter un plus lourd. Le réglable regroupe 7 poids en un : il te suit pendant des années.", 'corde': 'La corde classique a un vrai câble : il faut un plafond assez haut. La RENPHO sans fil a des poignées lestées sans câble : tu peux sauter même sous un plafond bas, et un compteur suit tes sauts.',
    'rouleau': 'Avec le rouleau, tu roules dessus avec le poids de ton corps : simple et efficace. Le pistolet masse tout seul, plus vite et plus précisément, même les zones difficiles comme les épaules.',
    'banc': "Le PASYOU se plie et se range contre un mur. Le Nicepeople a 8 positions de dossier pour varier davantage les exercices, et il est très robuste (jusqu'à 299 kg).", 'pot': 'Les deux sont de la créatine monohydrate. Optimum Nutrition est le meilleur prix au kilo. Creapure est la créatine fabriquée en Allemagne, réputée la plus contrôlée, mais plus chère au kilo.',
    'shaker': 'Les deux sont des whey de bonne qualité, avec environ 22 à 23 g de protéines par dose. Bulk est un peu moins chère : choisis surtout le parfum qui te tente.'}

# Modèles cités seulement dans les comparatifs (pour le panier)
EXTRA_NAMES = {
    "B0B6W4WDRX": "Tapis DH FitLife 1 cm",
    "B0GVGDYX6W": "Haltères DH FitLife 10 niveaux",
    "B09JC86WNK": "Barre de traction Sportneer",
    "B0BYP59FLD": "Kettlebell Yes4All néoprène",
}
