# EJERCICIO 6
#EAAP
# restaurante
import pyfiglet
import os
titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
from colorama import init, Fore,Back, Style
from rich.console import Console
console = Console()
menu = [] #creamos una lista vacia para almacenar los platos del menu
print(Fore.BLUE + "🍔 Bienvenido al restaurante!" + Style.RESET_ALL)
#creamos el bucle para mostrar el menu de opciones y permitir al usuario interactuar con el programa
while True:
    #mostramos el menu de opciones al usuario
    console.print("[bold blue] Seleccione una opción: [/bold blue]")
    console.print("➕[bold green] 1. Agregar un plato [/bold green]")
    console.print("🗑[bold green] 2. Eliminar un plato [/bold green]")
    console.print("📋[bold green] 3. Ver el menú [/bold green]")
    console.print("❌[bold green] 4. Salir [/bold green]")
    #el usuario ingresa su opcion
    opcion=console.input("👉[bold cyan] Ingrese su opción: [/bold cyan]")
    #opcion 1: agregar un plato al menu
    if opcion == "1":
        #pedimos el nombre del plato al usuario y lo agregamos a la lista del menu
        plato=console.input("🍽[bold cyan] Ingrese el nombre del plato: [/bold cyan]")
        menu.append(plato)
        console.print("✅[bold cyan] Plato agregado al menú! [/bold cyan]")
#opcion 2: eliminar un plato del menu
    elif opcion == "2":
        #pedimos el nombre del plato al usuario y lo eliminamos de la lista del menu si existe, sino mostramos un mensaje de error
        plato=console.input("🍽[bold cyan] Ingrese el nombre del plato a eliminar: [/bold cyan]")
        if plato in menu:
            menu.remove(plato)
            console.print("✅[bold cyan] Plato eliminado del menú! [/bold cyan]")
        else:
            console.print("❌[bold red] El plato no se encuentra en el menú! [/bold red]")
    elif opcion == "3":
        #evaluamos si esta vacio
        if len(menu) == 0:
            console.print("📋[bold yellow] El menú está vacío! [/bold yellow]")
        else:
            #con el for mostramos el menu al usuario enumerando cada plato con un numero
            console.print("📋[bold yellow] Menú del restaurante: [/bold yellow]")
            for idx, plato in enumerate(menu, start=1):
                console.print(f"🍽[bold cyan] {idx}. [/bold cyan]{plato}")
    elif opcion == "4":
        #mostramos despedida
        console.print("👋[bold magenta] Gracias por visitar el restaurante! [/bold magenta]")
        break
    else:
        #opcion invalida
        console.print("❌[bold red] Opción inválida! Por favor, intente de nuevo. [/bold red]")
            