#Stephanie Y. Lopez Chavoya
def display_mailing_label(name, address, city, state, zip):
    return (f"Person living here: {name}, address: {address}, the city is: {city}, and the state is: {state} with a zip code of: {zip}")
print(display_mailing_label("Stephanie Y. Lopez Chavoya", "1234 lucile street", "Seattle", "WA", "12677"))

def display_receipt(total_due, amount_paid):
    change = amount_paid - total_due
    print(f"Total Due: ${total_due:.2f}")
    print(f"Amount Paid: ${amount_paid:.2f}")

    if change > 0:
        print(f"Change Due: ${change:.2f}")
    else:
        print("No change is due.")
        print(f"Remaining total due is: ${abs(change):.2f}")

print(display_receipt(67.90, 30.90)) #Underpaided
print(display_receipt(30.90, 50.00)) #Overpaided
print(display_receipt(67.90, 67.91)) #One cent overpaided