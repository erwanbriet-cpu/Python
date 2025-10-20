# LFP

# Init variables

teams_point = {
    "Paris SG": 76,
    "Monaco": 67,
    "Brest": 61,
    "Lille": 59,
    "Nice": 55,
    "Lyon": 53,
    "Lens": 51,
}

equipesliste = list(teams_point)

cles_UCL = ["Paris SG", "Monaco"]
liste_UCL = [cle for cle in teams_point.keys() if cle in cles_UCL]

cles_EL = ["Brest", "Lille", "Nice"]
liste_EL = [cle for cle in teams_point.keys() if cle in cles_EL]


choix_user = int(input("Pour infos sur une compétition 1, Pour info sur une équipe 2. : "))

if choix_user == 1 :
    choix_compet = input("Choissisez entre UCL et EL : ")
    if choix_compet == "UCL":
        print("Les équipes qui joueront la Ligue Des Champions sont :",liste_UCL)
    elif choix_compet =="EL":
        print("Les équipes qui joueront la Ligue Europa sont :", liste_EL)
    else :
        print("Saisissez un nom de compétition valide")

if choix_user == 2 :
    for numero, cle in enumerate(teams_point.keys(), start=1):
        print(f"{numero} - {cle}")
    choix_equipe = int(input("Saisissez le numéro de l'équipe que vous voulez : "))
    for numero, (teams, points) in enumerate(teams_point.items(), start=1):
        if numero == choix_equipe :
            print(f"l'équipe de {teams} à terminer {numero}éme avec {points} points.")
            break
    else:
        print("Saisissez un numéro valide !")


    

