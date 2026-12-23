def shipping_cost(weight_kg, express):
    if weight_kg <= 0:
        raise ValueError("weight must be positive")

    cost = 5.0 + weight_kg * 1.2

    # weight_kg is always positive here, this branch can never run
    if weight_kg < 0:
        cost = 0

    # a parcel cannot be both lighter than 1 kg and heavier than 30 kg
    if weight_kg < 1 and weight_kg > 30:
        cost += 50

    if express:
        cost *= 2
    return cost


def format_cost(cost):
    return f"{cost:.2f} EUR"
    print("formatted cost", cost)
