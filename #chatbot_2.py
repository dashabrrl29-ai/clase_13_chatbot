#chatbot_2.py
print("Hola, soy BotPy. Escribe 'salir' para terminar.")
print("También puedo resolver sumas, restas, multiplicaciones y divisiones.")

while True:
    mensaje = input("Tú: ").lower()

    if mensaje == "hola":
        print("BotPy: ¡Hola! ¿Cómo estás?")

    elif mensaje == "bien":
        print("BotPy: Me alegro. ¿En qué te puedo ayudar?")

    elif mensaje == "adiós" or mensaje == "salir":
        print("BotPy: ¡Hasta luego!")
        break

    elif mensaje == "suma":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        print("BotPy: El resultado es:", a + b)

    elif mensaje == "resta":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        print("BotPy: El resultado es:", a - b)

    elif mensaje == "multiplicacion":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        print("BotPy: El resultado es:", a * b)

    elif mensaje == "division":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        if b == 0:
            print("BotPy: No se puede dividir entre cero.")
        else:
            print("BotPy: El resultado es:", a / b)

    else:
        print("BotPy: No entendí eso.")