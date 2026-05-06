# EAAP
# EJERCICIO 3
# Calculo de sueldo
import pyfiglet
titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
from colorama import init, Fore,Back, Style
from rich.console import Console
console = Console()
#creamos la funcion calcular para multiplicar las horas trabajadas por la cuota por hora
def calcular(horas,cuota):
    total=horas*cuota
    return total
#solicitamos los datos
horas=float(console.input("🔥[bold red] Ingrese el número de horas trabajadas: [/bold red]"))
cuota=float(console.input("🐷[bold red] Ingrese la cuota por hora: [/bold red]"))
total=calcular(horas,cuota)#creamos la variable total para almacenar el resultado de la funcion calcular
console.print("🐢[bold cyan] Sueldo total: [/bold cyan]", total)