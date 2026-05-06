# EJERCICIO 5
#EAAP
# RESUMEN DE TAREAS
import pyfiglet
titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
from colorama import init, Fore,Back, Style
from rich.console import Console
console = Console()
def resumentareas(t1,t2,t3,t4):#definimos la funcion para concatenar las tareas
    resumen = t1 + ", " + t2 + ", " + t3 + ", " + t4
    return resumen
#solicitamos los datos
t1 = console.input("👻[bold cyan] Ingrese la tarea 1: [/bold cyan]")
t2 = console.input("💀[bold blue] Ingrese la tarea 2: [/bold blue]")
t3 = console.input("💩[bold green] Ingrese la tarea 3: [/bold green]")
t4 = console.input("👻[bold yellow] Ingrese la tarea 4: [/bold yellow]")
resumen=resumentareas(t1,t2,t3,t4)#creamos la variable resumen para almacenar el resultado de la funcion resumentareas
console.print("🐢[bold magenta] Resumen de tareas: [/bold magenta]", resumen)