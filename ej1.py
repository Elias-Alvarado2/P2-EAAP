#EAAP
#EJERCICIO 1
#HORAS TRABAJADAS
import pyfiglet
titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
from colorama import init, Fore,Back, Style
from rich.console import Console
console = Console()
#definimos la funcion que calculara el total de horas trabajadas en la semana
def calcular(lunes, martes, miercoles, jueves, viernes):
    total_horas = lunes + martes + miercoles + jueves + viernes
    return total_horas  
#solicitamos los datos
lunes=float(console.input("🗒️[bold cyan] Ingrese las horas trabajadas el lunes: [/bold cyan]"))
martes=float(console.input("🗒️[bold cyan] Ingrese las horas trabajadas el martes: [/bold cyan]"))
miercoles=float(console.input("🗒️[bold cyan] Ingrese las horas trabajadas el miércoles: [/bold cyan]"))
jueves=float(console.input("🗒️[bold cyan] Ingrese las horas trabajadas el jueves: [/bold cyan]"))
viernes=float(console.input("🗒️[bold cyan] Ingrese las horas trabajadas el viernes: [/bold cyan]"))   
total=calcular(lunes,martes,miercoles,jueves,viernes)#creamos la variable total para almacenar el resultado de la funcion calcular
console.print("🗒️[bold] Total de horas trabajadas en la semana: [/bold]", total)