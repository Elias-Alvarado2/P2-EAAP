# EAAP
# EJERCICIO 4
# genearador de correo
import pyfiglet
titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
from colorama import init, Fore,Back, Style
from rich.console import Console
console = Console()
def generar(nombre,apellido,dominio):#definimos la funcion para generar el correo
    correo = nombre + "." + apellido + "@" + dominio
    return correo
#solicitamos los datos
nombre=console.input("🐷[bold cyan] Ingrese su nombre: [/bold cyan]")
apellido=console.input("🔥[bold blue] Ingrese su apellido: [/bold blue]")
dominio=console.input("🟢[bold green] Ingrese el dominio: [/bold green]")
correo=generar(nombre, apellido, dominio)#creamos la variable correo para almacenar el resultado de la funcion generar
console.print("🐢[bold pink] Su correo generado es: [/bold pink]", correo)