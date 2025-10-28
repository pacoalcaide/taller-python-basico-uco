# Importamos namedtuple desde la librería collections para simular un struct
from collections import namedtuple

# Definimos el "struct" llamado Pokemon con los campos vida, defensa, ataque y velocidad
Pokemon = namedtuple('Pokemon', ['vida', 'defensa', 'ataque',
'velocidad'])

# Creamos dos Pokémon con valores arbitrarios
pikachu = Pokemon(vida=100, defensa=40, ataque=60, velocidad=90)
charmander = Pokemon(vida=100, defensa=30, ataque=70, velocidad=80)

# Mostramos los datos de los Pokémon
print("Pikachu:", pikachu)
print("Charmander:", charmander)

# Simulamos una batalla simple usando un bucle for
# Cada iteración representa un turno de combate

for turno in range(1, 6): # 5 turnos de combate
    print(f"\nTurno {turno}:")
    
    # Determinamos quién ataca primero según la velocidad
    if pikachu.velocidad >= charmander.velocidad:
        # Pikachu ataca primero
        daño_pikachu = pikachu.ataque - charmander.defensa
        daño_pikachu = max(0, daño_pikachu)
        nueva_vida_charmander = charmander.vida - daño_pikachu
        charmander = charmander._replace(vida=nueva_vida_charmander)
        print(f"Pikachu ataca y causa {daño_pikachu} de daño a Charmander. Vida restante de Charmander: {charmander.vida}")
    
    # Si Charmander sobrevive, ataca
    if charmander.vida > 0:
        daño_charmander = charmander.ataque - pikachu.defensa
        daño_charmander = max(0, daño_charmander)
        nueva_vida_pikachu = pikachu.vida - daño_charmander
        pikachu = pikachu._replace(vida=nueva_vida_pikachu)
        print(f"Charmander ataca y causa {daño_charmander} de daño a Pikachu. Vida restante de Pikachu: {pikachu.vida}")
    else:
    # Charmander ataca primero
        daño_charmander = charmander.ataque - pikachu.defensa
        daño_charmander = max(0, daño_charmander)
        nueva_vida_pikachu = pikachu.vida - daño_charmander
        pikachu = pikachu._replace(vida=nueva_vida_pikachu)
        print(f"Charmander ataca y causa {daño_charmander} de daño a Pikachu. Vida restante de Pikachu: {pikachu.vida}")
    
    # Si Pikachu sobrevive, ataca
    if pikachu.vida > 0:
        daño_pikachu = pikachu.ataque - charmander.defensa
        daño_pikachu = max(0, daño_pikachu)
        nueva_vida_charmander = charmander.vida - daño_pikachu
        charmander = charmander._replace(vida=nueva_vida_charmander)
        print(f"Pikachu ataca y causa {daño_pikachu} de daño a Charmander. Vida restante de Charmander: {charmander.vida}")
    
    # Verificamos si alguno ha perdido toda su vida
    if pikachu.vida <= 0 or charmander.vida <= 0:
        break # Terminamos el combate si uno cae
    
# Resultado final
print("\nResultado final:")
if pikachu.vida > charmander.vida:
    print("¡Pikachu gana!")
elif charmander.vida > pikachu.vida:
    print("¡Charmander gana!")
else:
    print("¡Empate!")