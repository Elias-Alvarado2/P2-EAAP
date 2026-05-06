# EJERCICIO 7
# EAAP
# Lista de catalogos
import pyfiglet
import os

titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
from colorama import init, Fore, Back, Style
from rich.console import Console
catalogo=[] #creamos una lista vacia para almacenar los catalogos   
console = Console()
print(Fore.BLUE + "📚 Bienvenido a la biblioteca!" + Style.RESET_ALL)
#creamos el bucle para mostrar el menu de opciones y permitir al usuario interactuar con el programa
while True:
    #mostramos el menu de opciones al usuario
    console.print("[bold blue] Seleccione una opción: [/bold blue]")
    console.print("➕[bold green] 1. Agregar un libro [/bold green]")
    console.print("🗑[bold green] 2. Eliminar un libro [/bold green]")
    console.print("📋[bold green] 3. Ver el catálogo [/bold green]")
    console.print("❌[bold green] 4. Salir [/bold green]")
    #el usuario ingresa su opcion
    opcion=console.input("👉[bold cyan] Ingrese su opción: [/bold cyan]")
    #opcion 1: agregar un libro al catalogo
    if opcion == "1":
        #pedimos el nombre del libro al usuario y lo agregamos a la lista del catalogo
        libro=console.input("📚[bold cyan] Ingrese el nombre del libro: [/bold cyan]")
        catalogo.append(libro)
        console.print("✅[bold cyan] Libro agregado al catálogo! [/bold cyan]")
#opcion 2: eliminar un libro del catalogo
    elif opcion == "2":
        #pedimos el nombre del libro al usuario y lo eliminamos de la lista del catalogo si existe, sino mostramos un mensaje de error
        libro=console.input("📚[bold cyan] Ingrese el nombre del libro a eliminar: [/bold cyan]")
        if libro in catalogo:
            catalogo.remove(libro)
            console.print("✅[bold cyan] Libro eliminado del catálogo! [/bold cyan]")
        else:
            console.print("❌[bold red] El libro no se encuentra en el catálogo! [/bold red]")
    elif opcion == "3":
        #evaulamos si esta vacio
        if len(catalogo) == 0:
            console.print("📋[bold yellow] El catálogo está vacío! [/bold yellow]")
        else:
            #con el for mostramos el catalogo al usuario enumerando cada libro con un    numero
            console.print("📋[bold yellow] Catálogo de la biblioteca: [/bold yellow]")
            for idx, libro in enumerate(catalogo, start=1):
                  console.print(f"🍽[bold cyan] {idx}. [/bold cyan]{libro}")
    elif opcion == "4":
        #mostramos despedida
        console.print("👋[bold magenta] Gracias por visitar la biblioteca! [/bold magenta]")
        break
    else:
        #opcion invalida
        console.print("❌[bold red] Opción inválida! Por favor, intente de nuevo. [/bold red]")
    