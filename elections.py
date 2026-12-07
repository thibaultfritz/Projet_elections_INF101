# ===== 1. DONNÉES (S45) =====
# A : lireUnCandidat, lireListeCandidats, affichePrefs

# B : genererUnVotant, genererListeVotants, programme principal
import random
import matplotlib.pyplot as plt

def genererUnVotant(n):
    """Génère une liste aléatoire de préférences pour n candidats."""
    prefs = list(range(n))
    random.shuffle(prefs)
    return prefs

def genererListeVotants(nc, nv):
    """Génère une liste de nv listes de préférences pour nc candidats."""
    listeVotants = []
    for _ in range(nv):
        listeVotants.append(genererUnVotant(nc))
    return listeVotants

def programme_principal(nc,nv):
    

# ===== 1. DONNÉES (S45) - partie A =====

def lireUnCandidat(cands): #cands est une liste de noms des candidats qui ont déja été choisis
    #Demande un nom de candidat jusqu'à ce qu'il soit non vide et absent de cands, puis le renvoie.
    nom = input("Nom du candidat : ")
    while nom == "" or nom in cands:
        nom = input("Nom vide ou déjà saisi, recommencez : ")
    return nom


def lireListeCandidats(n):
    #Crée et renvoie une liste de n noms de candidats non vides et tous différents.
    cands = []
    for i in range(n):
        cands.append(lireUnCandidat(cands))
    return cands


def affichePrefs(prefs, cands, v):
    #Affiche les noms des candidats dans l'ordre de préférence du votant numéro v.
    texte = "Prefs du votant " + str(v) + " :"
    for c in prefs[v]:
        texte += " " + cands[c] + " ;"
    print(texte)

# ===== 2. SCRUTIN MAJORITAIRE (S46) =====
# A : compterVoix, gagnant, scrutinMaj1Tour





# B : compterVoixSel, deuxPremiers, scrutinMaj2Tours

def compterVoixSel(prefs, qualif):
    """Compte les voix obtenues par chaque candidat parmi la sélection qualif."""
    nc = len(prefs[0])
    voix = [0] * nc
    for votant in prefs:
        for cand in votant:
            if cand in qualif:
                voix[cand] += 1
                break  # Dès qu'on trouve le premier préféré parmi les qualifiés
    return voix


def deuxPremiers(prefs):
    """Renvoie les indices des 2 candidats ayant reçu le plus de voix au 1er tour.
    Effectue un seul parcours de la liste des votants."""
    nc = len(prefs[0])
    voix = [0] * nc
    for votant in prefs:
        voix[votant[0]] += 1

    max1 = -1
    cand1 = -1
    max2 = -1
    cand2 = -1

    for i in range(nc):
        # En cas d'ex-aequo, on garde le plus grand numéro (>=)
        if voix[i] >= max1:
            max2 = max1
            cand2 = cand1
            max1 = voix[i]
            cand1 = i
        elif voix[i] >= max2:
            max2 = voix[i]
            cand2 = i

    # Renvoie les deux numéros triés par ordre croissant
    if cand1 < cand2:
        return [cand1, cand2]
    else:
        return [cand2, cand1]


def scrutinMaj2Tours(prefs, cands):
    """Organise le scrutin majoritaire à 2 tours et affiche les résultats."""
    nc = len(cands)
    voix_t1 = [0] * nc
    for votant in prefs:
        voix_t1[votant[0]] += 1

    qualif = deuxPremiers(prefs)
    print(f"Qualifiés au 2e tour : {cands[qualif[0]]} ({voix_t1[qualif[0]]} voix) et {cands[qualif[1]]} ({voix_t1[qualif[1]]} voix)")

    voix_t2 = compterVoixSel(prefs, qualif)
    gagnant_id = qualif[0]
    if voix_t2[qualif[1]] >= voix_t2[qualif[0]]:
        gagnant_id = qualif[1]

    print(f"Gagnant du 2e tour : {cands[gagnant_id]} avec {voix_t2[gagnant_id]} voix")
    return gagnant_id

# ===== 3. VOTE ALTERNATIF ET BORDA (S47) =====
# A : perdant, voteAlternatif
# B : compterPoints, voteBorda

def compterPoints(prefs):
    """Calcule les points Borda de chaque candidat."""
    nc = len(prefs[0])
    points = [0] * nc
    for votant in prefs:
        for rang, cand in enumerate(votant):
            points[cand] += (nc - rang)
    return points

def voteBorda(prefs, cands):
    """Détermine et affiche le gagnant selon la méthode de Borda."""
    points = compterPoints(prefs)
    max_pts = -1
    gagnant_id = -1
    for i in range(len(cands)):
        if points[i] >= max_pts:
            max_pts = points[i]
            gagnant_id = i
    print(f"Gagnant {cands[gagnant_id]} avec {max_pts} voix")
    return gagnant_id

# ===== 4. TESTS ET ANALYSE (S48) =====
# A : compterBulletins, afficheClassement
# B : tests automatisés (3.3)

def tests_automatises(nb_tests, nc, nv):
    """Automatise les tests pour comparer les différentes méthodes sur des populations aléatoires."""
    cands = [f"Cand_{i}" for i in range(nc)]
    diff_count = 0
    total_gagnants = 0

    for _ in range(nb_tests):
        prefs = genererListeVotants(nc, nv)

        # 1. Maj 1 tour
        voix1 = [0] * nc
        for v in prefs:
            voix1[v[0]] += 1
        max_v1, g1 = -1, -1
        for i in range(nc):
            if voix1[i] >= max_v1:
                max_v1, g1 = voix1[i], i

        # 2. Maj 2 tours
        qualif = deuxPremiers(prefs)
        voix2 = compterVoixSel(prefs, qualif)
        g2 = qualif[1] if voix2[qualif[1]] >= voix2[qualif[0]] else qualif[0]

        # 3. Vote alternatif
        en_lice = list(range(nc))
        while len(en_lice) > 1:
            voix_alt = compterVoixSel(prefs, en_lice)
            min_v, perdant = float('inf'), -1
            for c in en_lice:
                if voix_alt[c] < min_v:
                    min_v, perdant = voix_alt[c], c
            en_lice.remove(perdant)
        g3 = en_lice[0]

        # 4. Borda
        pts = compterPoints(prefs)
        max_p, g4 = -1, -1
        for i in range(nc):
            if pts[i] >= max_p:
                max_p, g4 = pts[i], i

        gagnants = {g1, g2, g3, g4}
        if len(gagnants) > 1:
            diff_count += 1
        total_gagnants += len(gagnants)

    pourcentage_diff = (diff_count / nb_tests) * 100
    moyenne_gagnants = total_gagnants / nb_tests

    print(f"Sur {nb_tests} simulations ({nv} votants, {nc} candidats) :")
    print(f"- Pourcentage de résultats différents entre les méthodes : {pourcentage_diff:.2f}%")
    print(f"- Nombre moyen de gagnants différents : {moyenne_gagnants:.2f}")
# ===== 5. STATISTIQUES (S49) =====
# A : mesElecteurs, genererAges, genererGenres, statsElectorat
# B : graphiques matplotlib

def graphiquesMatplotlib(prefs, cands, ages, genres):
    """Génère les graphiques statistiques demandés (histogramme et boxplot)."""
    nc = len(cands)
    voix = [0] * nc
    for p in prefs:
        voix[p[0]] += 1

    plt.figure(figsize=(12, 5))

    # 1. Histogramme du nombre de votants par candidat
    plt.subplot(1, 2, 1)
    plt.bar(cands, voix, color='orange', edgecolor='black')
    plt.title("Nombre de votants par candidat (1er tour)")
    plt.xlabel("Candidats")
    plt.ylabel("Nombre de voix")

    # 2. Boxplot de la répartition des âges par candidat
    electeurs_par_cand = {i: [] for i in range(nc)}
    for v_id, p in enumerate(prefs):
        electeurs_par_cand[p[0]].append(v_id)

    ages_par_cand = [[ages[v] for v in electeurs_par_cand[i]] for i in range(nc)]

    plt.subplot(1, 2, 2)
    plt.boxplot(ages_par_cand, labels=cands)
    plt.title("Répartition des âges par candidat")
    plt.xlabel("Candidats")
    plt.ylabel("Âge")

    plt.tight_layout()
    plt.show()

# ===== 6. PROGRAMME PRINCIPALE
def programme_principal():
    nv = int(input("Entrez le nombre de votants : "))
    nc = int(input("Entrez le nombre de candidats : "))

    cands = []
    for i in range(nc):
        nom = input(f"Nom du candidat {i + 1} : ")
        cands.append(nom)

    prefs = genererListeVotants(nc, nv)

    print("\n--- SCRUTIN MAJORITAIRE À 2 TOURS ---")
    scrutinMaj2Tours(prefs, cands)

    print("\n--- MÉTHODE DE BORDA ---")
    voteBorda(prefs, cands)

    print("\n--- TESTS AUTOMATISÉS ---")
    tests_automatises(100, nc, nv)

    # Test optionnel des graphiques avec des données factices pour les âges/genres
    ages_test = [random.randint(18, 80) for _ in range(nv)]
    genres_test = [random.choice(['h', 'f', 'autre']) for _ in range(nv)]

    print("\nAffichage des graphiques Matplotlib...")
    graphiquesMatplotlib(prefs, cands, ages_test, genres_test)