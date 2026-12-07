# INF101 - Élections
# A et B indiquent la répartition du plan de travail.
from os import name
from random import randint
import random
import matplotlib.pyplot as plt

# 1.1  Les candidats  |  S45 - A

def lireUnCandidat(cands):
    nom = input("Nom du candidat : ")
    # On redemande le nom si il est vide ou déja pris.
    while nom.strip() == "" or nom in cands:
        nom = input("Nom vide ou déjà saisi, recommencez : ")
    return nom


def lireListeCandidats(n):
    cands = []
    for i in range(n):
        # On vérifie le nouveau nom avec ceux qu’on a déjà.
        cands.append(lireUnCandidat(cands))
    return cands

# 1.2  Les votants  |  S45 - B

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

# 1.3  Afficher les préférences  |  S45 - A

def affichePrefs(prefs, cands, v):
    texte = "Prefs du votant " + str(v) + " :"
    # c est un numéro, cands[c] donne le nom correspondant.
    for c in prefs[v]:
        texte += " " + cands[c] + " ;"
    print(texte)


# 2.1  Scrutin majoritaire à un tour  |  S46 - A

def compterVoix(prefs):
    nb_candidats = len(prefs[0])
    voix = [0] * nb_candidats
    for classement in prefs:
        # La première case contient le numéro du candidat préféré.
        candidat_prefere = classement[0]
        voix[candidat_prefere] += 1
    return voix


def gagnant(voix):
    meilleur = 0
    for c in range(1, len(voix)):
        # A égalité on prend le plus grand numéro.
        if voix[c] >= voix[meilleur]:
            meilleur = c
    return meilleur


def scrutinMaj1Tour(prefs, cands):
    voix = compterVoix(prefs)
    # Le même numéro sert à retrouver le nom et le score.
    elu = gagnant(voix)
    print("Gagnant :", cands[elu], "avec", voix[elu], "voix")
    return elu

# 2.2  Scrutin majoritaire à deux tour  |  S46 - B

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
    print(
        f"Qualifiés au 2e tour : {cands[qualif[0]]} ({voix_t1[qualif[0]]} voix) et {cands[qualif[1]]} ({voix_t1[qualif[1]]} voix)")

    voix_t2 = compterVoixSel(prefs, qualif)
    gagnant_id = qualif[0]
    if voix_t2[qualif[1]] >= voix_t2[qualif[0]]:
        gagnant_id = qualif[1]

    print(f"Gagnant du 2e tour : {cands[gagnant_id]} avec {voix_t2[gagnant_id]} voix")
    return gagnant_id
# 3.1  Vote alternatif  |  S47 - A

def perdant(voix):
    minimum = 0
    for i in range(1, len(voix)):
        # Avec < on garde le premier minimum en cas d’égalité.
        if voix[i] < voix[minimum]:
            minimum = i
    return minimum


def voteAlternatif(prefs, cands, disp=False):
    qualifies = list(range(len(cands)))

    while len(qualifies) > 1:
        # Cette fonction de la partie B recompte les voix des qualifiés.
        voix = compterVoixSel(prefs, qualifies)

        scores = []
        for candidat in qualifies:
            scores.append(voix[candidat])

        # Si qualifies vaut [0, 2], la position 1 désigne le candidat 2.
        position = perdant(scores)
        elimine = qualifies[position]
        if disp:
            print(cands[elimine], "éliminé avec", voix[elimine], "voix")
        qualifies.remove(elimine)

    print("Gagnant :", cands[qualifies[0]], "avec", len(prefs), "voix")
    return qualifies[0]

# 3.2  Methode de Borda  |  S47 - B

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

# 3.3  Quelque Test  |  S47 - B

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

# 4  Analyse des résultats  |  S48 - A

def compterBulletins(cands, bulls):
    comptes = {"blanc": 0, "nul": 0}
    for nom in cands:
        comptes[nom] = 0

    # Une chaîne vide donne un blanc, un nom inconnu donne un nul.
    for bulletin in bulls:
        if bulletin == "":
            comptes["blanc"] += 1
        elif bulletin in cands:
            comptes[bulletin] += 1
        else:
            comptes["nul"] += 1
    return comptes


def afficheClassement(dico, pourcentage=False):
    restants = []
    total = 0
    # Seuls les votes pour les candidats comptent dans le total.
    for nom in dico:
        if nom != "blanc" and nom != "nul":
            restants.append(nom)
            total += dico[nom]

    if pourcentage:
        print("Voix exprimées :", total)

    precedent = -1
    position = 1
    # On cherche à chaque tour le meilleur score restant.
    while restants:
        premier = restants[0]
        for nom in restants:
            if dico[nom] > dico[premier]:
                premier = nom
            # En cas d’égalité on départage les noms par ordre alphabétique.
            elif dico[nom] == dico[premier] and nom < premier:
                premier = nom
        score = dico[premier]
        rang = position
        # Deux candidats 2e occupent les places 2 et 3. Le suivant est 4e.
        if score == precedent:
            rang = "-"

        if pourcentage:
            taux = 0
            # On évite de diviser par zéro si tous les votes sont blancs ou nuls.
            if total > 0:
                taux = round(100 * score / total, 2)
            print(rang, premier, taux, "%")
        else:
            print(rang, premier, score)

        restants.remove(premier)
        precedent = score
        position += 1


# 5.1  Statistiques sur les électeurs  |  S49 - A

def mesElecteurs(prefs):
    electeurs = {}
    if prefs:
        for candidat in range(len(prefs[0])):
            electeurs[candidat] = []

    for v in range(len(prefs)):
        candidat = prefs[v][0]
        # On range le numéro du votant avec les autres électeurs du candidat.
        electeurs[candidat].append(v)
    return electeurs


def genererAges(n):
    ages = []
    for i in range(n):
        # Les deux bornes sont incluses.
        ages.append(randint(18, 90))
    return ages


def genererGenres(n):
    genres = []
    choix = ["h", "f", "autre"]
    for i in range(n):
        # On tire une position dans la liste des trois choix.
        indice = randint(0, 2)
        genres.append(choix[indice])
    return genres


def statsElectorat(prefs, cands, ages, genres):
    groupes = mesElecteurs(prefs)
    resultats = {}
    for candidat in range(len(cands)):
        votants = groupes.get(candidat, [])
        print(cands[candidat])
        print("Électeurs :", votants)

        total_age = 0
        distribution = {"h": 0, "f": 0, "autre": 0}
        # Le meme indice v sert pour l’âge et le genre.
        for v in votants:
            total_age += ages[v]
            distribution[genres[v]] += 1

        # Sans électeur on laisse la moyenne à None.
        moyenne = None
        if votants:
            moyenne = round(total_age / len(votants), 2)
            # On transforme les effectifs en pourcentages pour ce candidat.
            for genre in distribution:
                nombre = distribution[genre]
                pourcentage = 100 * nombre / len(votants)
                distribution[genre] = round(pourcentage, 2)
            print("Moyenne d'âge :", moyenne, "ans")
            print("Répartition en % :", distribution)
        else:
            print("Aucun électeur")

        resultats[candidat] = {"moyenne": moyenne, "distribution": distribution}
    return resultats

# 5.2  Affichage Graphique  |  S49 - B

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
    plt.boxplot(ages_par_cand, tick_labels=cands)
    plt.title("Répartition des âges par candidat")
    plt.xlabel("Candidats")
    plt.ylabel("Âge")

    plt.tight_layout()
    plt.show()

# Programme Principal  |  S49 - B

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