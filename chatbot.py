# chatbot.py
def chatbot(): #simplemente ayuda a organizar
    print("Hola, soy un chatbot. Escribe 'salir' para terminar.\n")
    while True:
        user_input = input(" ").lower()
    if user_input == "salir":
        print("Hasta luego. Fue bonito mientras duro. \n")
        break
    elif "hola" in user_input or "buenas" in user_input:
        print("Hola, cómo estás? \n")
    elif "bien" in user_input:
        print("Me alegro mucho 😊 \n")
    elif "mal" in user_input:
        print("Lo siento… Espero que mejores pronto. \n")
    elif "que pasa" in user_input:
        print("Un burro por tu casa. \n")
    elif "y si no pasa" in user_input:
        print("Va por el Whatsapp. \n")
    else:
        print("No te entiendo. \n")

if __name__ == "__main__":
    chatbot()