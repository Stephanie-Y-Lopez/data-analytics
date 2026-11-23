#stephanie Y. Lopez Chavoya
import random
products = ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Webcam','Headset', 'Docking Station', 'USB Hub', 'Desk Lamp', 'SurgeProtector']
product_of_the_day = random.choice(products)
print(f"The random product of the day is: {product_of_the_day}")

random_product_survey = random.sample(products, 3)
print(f"The random productS of the day is: {random_product_survey}")

display_products = random.shuffle(products)
print(f"The products are: {display_products}")

daily_transactions = random.randint(50,300)
print(f"The daily transaction count today was: {daily_transactions}")