# INF101 - Élections
# A et B indiquent la répartition du plan de travail.

from random import randint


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
    l_candidats = []
    for k in range(n):
        l_candidats.append(k)

    # On fixe les places une par une en partant de la fin.
    for i in range(n - 1, 0, -1):
        j = randint(0, i)
        # On garde la première valeur le temps de faire l’échange.
        temp = l_candidats[i]
        l_candidats[i] = l_candidats[j]
        l_candidats[j] = temp
    return l_candidats


def genererListeVotants(nc, nv):
    l_votants = []
    for k in range(nv):
        # Chaque ligne contient le classement complet d’un votant.
        l_votants.append(genererUnVotant(nc))
    return l_votants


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


# Exemple à lancer avec 3 candidats et 5 votants

if __name__ == "__main__":
    cands = lireListeCandidats(3)
    print(cands)

    # Pour un tirage au hasard, remplacer la liste par genererListeVotants(3, 5).
    prefs = [
        [0, 1, 2],
        [0, 2, 1],
        [1, 0, 2],
        [2, 0, 1],
        [0, 2, 1]
    ]

    affichePrefs(prefs, cands, 0)
    # Avec ces cinq votes on doit trouver [3, 1, 1].
    voix = compterVoix(prefs)
    print("Nombre de voix :", voix)
    print("Numéro du gagnant :", gagnant(voix))
    scrutinMaj1Tour(prefs, cands)
