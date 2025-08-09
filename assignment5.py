# ===========Activity 1================
# Classe de base : Smartphone
# ===========================
class Smartphone:
    def __init__(self, brand, model, price):
        # Attributs publics
        self.brand = brand
        self.model = model
        # Attribut encapsulé (privé avec double underscore)
        self.__price = price

    def call(self, number):
        print(f"📞 Appel en cours vers {number}...")

    def get_price(self):
        """Méthode pour accéder au prix (encapsulation)"""
        return self.__price

    def set_price(self, new_price):
        """Méthode pour modifier le prix avec contrôle"""
        if new_price > 0:
            self.__price = new_price
        else:
            print("❌ Le prix doit être positif.")

    def info(self):
        print(f"{self.brand} {self.model} - {self.__price} €")


# ==============================
# Sous-classe : GamingSmartphone
# ==============================
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, price, gpu_model):
        # Appel du constructeur parent
        super().__init__(brand, model, price)
        # Nouvel attribut spécifique
        self.gpu_model = gpu_model

    def play_game(self, game_name):
        print(f"🎮 Lancement de {game_name} avec GPU {self.gpu_model}...")


# ======== TEST =========
phone1 = Smartphone("Samsung", "S24", 999)
phone1.info()
phone1.call("0601020304")
phone1.set_price(899)
print("💰 Nouveau prix :", phone1.get_price())

gaming_phone = GamingSmartphone("Asus", "ROG Phone 7", 1499, "Adreno 740")
gaming_phone.info()
gaming_phone.play_game("Genshin Impact")




# ===========ACtivity 2================
# Classe de base : Vehicle
# ===========================
class Vehicle:
    def move(self):
        print("Le véhicule se déplace.")

# ===========================
# Classe fille : Car
# ===========================
class Car(Vehicle):
    def move(self):
        print("🚗 La voiture conduit sur la route.")

# ===========================
# Classe fille : Plane
# ===========================
class Plane(Vehicle):
    def move(self):
        print("✈️ L'avion vole dans le ciel.")

# ===========================
# Classe fille : Boat
# ===========================
class Boat(Vehicle):
    def move(self):
        print("⛵ Le bateau navigue sur l'eau.")


# ======== TEST =========
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # Polymorphisme : même méthode, comportement différent

