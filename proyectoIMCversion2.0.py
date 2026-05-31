import tkinter as tk

# Clase Persona
class Persona:
    def __init__(self, peso, altura):
        self.peso = peso
        self.altura = altura

    def calcular_imc(self):
        return self.peso / (self.altura ** 2)

    def clasificacion(self):
        imc = self.calcular_imc()

        if imc < 18.5:
            return "Bajo peso"
        elif imc < 25:
            return "Peso normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"

    def consejo(self):
        estado = self.clasificacion()

        if estado == "Bajo peso":
            return "mal mi querido amigo, tienes que llevar una alimentacion equilibrada y consultar a un especialista."
        elif estado == "Peso normal":
            return "¡Muy bien ijo eso quiere decir q Mantienes un peso saludable!. Continua con buenos habitos."
        elif estado == "Sobrepeso":
            return "Se recomienda realizar actividad fisica y mejorar los habitos alimenticios."
        else:
            return "Es recomendable consultar a un profesional de la salud para orientacion."


def proceso():
    peso = float(entrada1.get())
    altura = float(entrada2.get())

    persona = Persona(peso, altura)

    imc = persona.calcular_imc()
    estado = persona.clasificacion()
    consejo = persona.consejo()

    etiquetaresultado.config(
        text=f"Tu IMC es de: {round(imc,2)}\nClasificacion: {estado}\nConsejo: {consejo}"
    )


ventana = tk.Tk()
ventana.title("Calculador de IMC")
ventana.geometry("700x500")

textotitulo = tk.Label(
    ventana,
    text="=== CALCULADOR DE IMC ===",
    font=("Impact", 26)
)
textotitulo.pack()

textosub = tk.Label(
    ventana,
    text="¿Consideras que estas sano?\nCalcula tu indice de masa corporal ahora.\nIntroduce tu peso en kg",
    font=("Times New Roman", 14, "bold")
)
textosub.pack()

entrada1 = tk.Entry(ventana)
entrada1.pack()

textoaltura = tk.Label(
    ventana,
    text="Introduce tu altura en metros",
    font=("Times New Roman", 14, "bold")
)
textoaltura.pack()

entrada2 = tk.Entry(ventana)
entrada2.pack()

botoncalcular = tk.Button(
    ventana,
    text="Calcular",
    font="bold",
    command=proceso
)
botoncalcular.pack()

etiquetaresultado = tk.Label(
    ventana,
    text="¿Cuál será tu resultado?",
    font=("Arial", 12)
)
etiquetaresultado.pack()

ventana.mainloop()
