# ==============================
# Programme : Lecture, traitement et écriture avec gestion d'erreurs
# Objectif :
# 1. Lire un fichier demandé par l'utilisateur.
# 2. Gérer les erreurs si le fichier n'existe pas ou ne peut pas être lu.
# 3. Créer un nouveau fichier avec une version modifiée du texte.
# ==============================

# Demander le nom du fichier à l'utilisateur
filename = input("Entrez le nom du fichier à lire : ")

try:
    # Ouverture du fichier en lecture
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    # Compter le nombre de mots
    word_count = len(content.split())

    # Modifier le texte (ici : le mettre en majuscules)
    modified_content = content.upper()

    # Écrire le texte modifié et le nombre de mots dans un nouveau fichier
    output_filename = "modified_" + filename
    with open(output_filename, "w", encoding="utf-8") as file:
        file.write("=== TEXTE EN MAJUSCULES ===\n")
        file.write(modified_content + "\n")
        file.write(f"\nNombre total de mots : {word_count}\n")

    print(f"✅ Le fichier '{output_filename}' a été créé avec succès !")

except FileNotFoundError:
    print(f"❌ Erreur : Le fichier '{filename}' est introuvable.")
except PermissionError:
    print(f"❌ Erreur : Vous n'avez pas les droits pour lire '{filename}'.")
except Exception as e:
    print(f"⚠️ Une erreur inattendue est survenue : {e}")
