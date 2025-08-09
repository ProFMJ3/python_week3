# Fonction pour calculer le prix final après application d'une réduction
def calculate_discount(price, discount_percent):
    """
    Calcule le prix final après réduction.
    :param price: prix original
    :param discount_percent: pourcentage de réduction
    :return: prix final après réduction ou prix original si réduction < 20%
    """
    if discount_percent >= 20:  # Vérifie si la réduction est de 20% ou plus
        discount_amount = price * (discount_percent / 100)  # Montant de la réduction
        final_price = price - discount_amount  # Prix final après réduction
        return final_price
    else:
        return price  # Si réduction < 20%, on retourne le prix original

# Programme principal
try:
    # Demande à l'utilisateur d'entrer le prix original
    original_price = float(input("Enter the original price: "))
    
    # Demande à l'utilisateur d'entrer le pourcentage de réduction
    discount_percent = float(input("Enter the discount percentage: "))
    
    # Appel de la fonction pour calculer le prix final
    final_price = calculate_discount(original_price, discount_percent)
    
    # Vérifie si une réduction a été appliquée
    if discount_percent >= 20:
        print(f"Discount applied. Final price: ${final_price:.2f}")
    else:
        print(f"No discount applied. Price remains: ${original_price:.2f}")

except ValueError:
    # Gère l'erreur si l'utilisateur entre autre chose qu'un nombre
    print("Invalid input. Please enter numeric values.")
