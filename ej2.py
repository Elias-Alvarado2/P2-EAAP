# EAAP
# EJERCICIO 2
# Concatenar proyectos
import pyfiglet
titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
from colorama import init, Fore,Back, Style
from rich.console import Console
console = Console()
def concatenar(p1, p2, p3):#definimos la funcion para concatenar los nombres de los proyectos
    resultado = p1 + " " + p2 + " " + p3
    return resultado
#pedimos los datos
p1 = console.input("🗒️[bold cyan] Ingrese el nombre del primer proyecto: [/bold cyan]")
p2 = console.input("🗒️[bold cyan] Ingrese el nombre del segundo proyecto: [/bold cyan]")
p3 = console.input("🗒️[bold cyan] Ingrese el nombre del tercer proyecto: [/bold cyan]")
resultado = concatenar(p1, p2, p3)#creamos la variable resultado para almacenar el resultado de la funcion concatenar
console.print("🐢[bold] Nombre completo de los proyectos: [/bold]", resultado)
