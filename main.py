import json
import os

FICHIER_SAUVEGARDE = "taches.json"


def charger_taches():
    if os.path.exists(FICHIER_SAUVEGARDE):
        try:
            with open(FICHIER_SAUVEGARDE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
        except (json.JSONDecodeError, OSError):
            pass
    return []


def sauvegarder_taches(taches):
    try:
        with open(FICHIER_SAUVEGARDE, "w", encoding="utf-8") as f:
            json.dump(taches, f, ensure_ascii=False, indent=2)
    except OSError:
        print("Attention : impossible de sauvegarder les tâches dans le fichier JSON.")


def ajouter_tache(taches):
    titre = input("Entrez le titre de la tâche : ").strip()
    if not titre:
        print("Le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    sauvegarder_taches(taches)
    print("Tâche ajoutée avec succès.")


def afficher_taches(taches):
    if not taches:
        print("Aucune tâche enregistrée.")
        return
    print("\n--- Liste des tâches ---")
    for idx, tache in enumerate(taches, start=1):
        etat = "Terminée" if tache.get("terminee") else "À faire"
        print(f"{idx}. [{etat}] {tache.get('titre', '')}")


def rechercher_tache(taches):
    mot_cle = input("Entrez un mot-clé à rechercher : ").strip().lower()
    if not mot_cle:
        print("Veuillez saisir un mot-clé valide.")
        return
    resultats = [
        (idx, t)
        for idx, t in enumerate(taches, start=1)
        if mot_cle in t.get("titre", "").lower()
    ]
    if not resultats:
        print("Aucune tâche correspondante trouvée.")
        return
    print("\n--- Résultats de recherche ---")
    for idx, tache in resultats:
        etat = "Terminée" if tache.get("terminee") else "À faire"
        print(f"{idx}. [{etat}] {tache.get('titre', '')}")


def demander_index_valide(taches):
    if not taches:
        print("La liste des tâches est vide.")
        return None
    saisie = input("Entrez le numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Numéro invalide : veuillez saisir un entier.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print(f"Erreur : aucune tâche ne porte le numéro {numero}.")
        return None
    return numero - 1


def modifier_tache(taches):
    afficher_taches(taches)
    index = demander_index_valide(taches)
    if index is None:
        return
    nouveau_titre = input("Entrez le nouveau titre : ").strip()
    if not nouveau_titre:
        print("Modification annulée : le titre ne peut pas être vide.")
        return
    taches[index]["titre"] = nouveau_titre
    sauvegarder_taches(taches)
    print("Titre de la tâche modifié avec succès.")


def supprimer_tache(taches):
    afficher_taches(taches)
    index = demander_index_valide(taches)
    if index is None:
        return
    titre_cible = taches[index]["titre"]
    confirmation = input(f"Confirmer la suppression de « {titre_cible} » (o/n) ? ").strip().lower()
    if confirmation in ("o", "oui", "y", "yes"):
        taches.pop(index)
        sauvegarder_taches(taches)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def marquer_terminee(taches):
    afficher_taches(taches)
    index = demander_index_valide(taches)
    if index is None:
        return
    taches[index]["terminee"] = True
    sauvegarder_taches(taches)
    print("Tâche marquée comme « Terminée ».")


def afficher_menu():
    print("\n=== Gestionnaire de tâches (V2) - Kacem Yakoubi ===")
    print("1. Ajouter")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")


def main():
    taches = charger_taches()
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_tache(taches)
        elif choix == "2":
            afficher_taches(taches)
        elif choix == "3":
            rechercher_tache(taches)
        elif choix == "4":
            modifier_tache(taches)
        elif choix == "5":
            supprimer_tache(taches)
        elif choix == "6":
            marquer_terminee(taches)
        elif choix == "0":
            sauvegarder_taches(taches)
            print("Au revoir.")
            break
        else:
            print("Choix invalide : veuillez sélectionner une option entre 1 et 7.")


if __name__ == "__main__":
    main()
