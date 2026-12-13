from sklearn.tree import DecisionTreeClassifier

examples = [
    # --- FIRE (0) ---
    [39, 52, 43], # Charmander
    [55, 70, 45], # Growlithe
    [65, 130, 60], # Flareon
    [50, 85, 55], # Ponyta

    # --- WATER (1) ---
    [44, 48, 65], # Squirtle
    [50, 52, 48], # Psyduck
    [130, 65, 60], # Vaporeon
    [41, 64, 45], # Dratini

    # --- GRASS (2) ---
    [45, 49, 49], # Bulbasaur
    [65, 55, 115], # Tangela
    [65, 110, 130], # Leafeon
    [50, 75, 35] # Bellsprout
]

num_types = [
    0, 0, 0, 0,
    1, 1, 1, 1,
    2, 2, 2, 2
]

ai_model = DecisionTreeClassifier(random_state=1)

ai_model.fit(examples, num_types)

def start_game():
    hp = int(input("\nInsert your pokemon's hp: "))
    attack = int(input("Insert your pokemon's attack: "))
    defense = int(input("Insert your pokemon's defense: "))

    pokemon = [[hp, attack, defense]]

    prediction = ai_model.predict(pokemon)
    if prediction == 0:
        print(f"\nI think its type is... FIRE!")
    elif prediction == 1:
        print(f"\nI think its type is... WATER!")
    elif prediction == 2:
        print(f"\nI think its type is... GRASS!")

    while True:
        play_again = input("Would you like to play again? (y/n): ").strip().lower()
        if play_again == "y":
            start_game()
        elif play_again == "n":
            break
        else:
            print("Your answer is not valid! Please try again.\n")


print("I'll try to guess the type of your pokemon!")
start_game()

