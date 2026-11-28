#Stephanie Y. Lopez Chavoya
class restaurant: 
    def __init__(self, restaurant_name, food_type):
        self.restaurant_name = restaurant_name
        self.food_type = food_type
    def describe_rest(self):
        print(f"{self.restaurant_name} serves {self.food_type}.")
    def rest_open(self):
        print(f"{self.restaurant_name} is open.")

restaurant_1 = restaurant("Olive Garden", "Italian Food")
restaurant_2 = restaurant("Vons 1000 spirits", "Italian Food")
restaurant_3 = restaurant("Kikis breakfast", "Mexican Food")

restaurant_1.describe_rest()
restaurant_1.rest_open()

restaurant_2.describe_rest()
restaurant_2.rest_open()

restaurant_3.describe_rest()
restaurant_3.rest_open()