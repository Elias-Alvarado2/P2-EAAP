# EJERCICIO 8
# EAAP
# inventario de productos
import pyfiglet
import os
titulo = pyfiglet.figlet_format("EAAP")
print(titulo)
inventario=[]
from colorama import init, Fore, Back, Style
from rich.console import Console  
console = Console()
print(Fore.BLUE + "📚 Bienvenido al inventario!" + Style.RESET_ALL)
#creamos el bucle para mostrar el menu de opciones y permitir al usuario interactuar con el programa
while True:
    #mostramos el menu de opciones al usuario
    console.print("[bold blue] Seleccione una opción: [/bold blue]")
    console.print("➕[bold green] 1. Agregar un producto [/bold green]")
    console.print("🗑[bold green] 2. Eliminar un producto [/bold green]")
    console.print("📋[bold green] 3. Ver el inventario [/bold green]")
    console.print("❌[bold green] 4. Salir [/bold green]")
    #el usuario ingresa su opcion
    opcion=console.input("👉[bold cyan] Ingrese su opción: [/bold cyan]")
    #opcion 1: agregar un producto al inventario
    if opcion == "1":
        #pedimos el nombre del producto al usuario y lo agregamos a la lista del inventario
        producto=console.input("�[bold cyan] Ingrese el nombre del producto: [/bold cyan]")
        inventario.append(producto)
        console.print("✅[bold cyan] Producto agregado al inventario! [/bold cyan]")
#opcion 2: eliminar un producto del inventario
    elif opcion == "2":
        #pedimos el nombre del producto al usuario y lo eliminamos de la lista del inventario si existe, sino mostramos un mensaje de error
        producto=console.input("[bold cyan] Ingrese el nombre del producto a eliminar: [/bold cyan]")
        if producto in inventario:
            inventario.remove(producto)
            console.print("✅[bold cyan] Producto eliminado del inventario! [/bold cyan]")
        else:
            console.print("❌[bold red] El producto no se encuentra en el inventario! [/bold red]")
    elif opcion == "3":
        #evaulamos si esta vacio
        if len(inventario) == 0:
            console.print("📋[bold yellow] El inventario está vacío! [/bold yellow]")
        else:
            #con el for mostramos el inventario al usuario enumerando cada producto con un numero
            console.print("📋[bold yellow] Inventario de la tienda: [/bold yellow]")
            for idx, producto in enumerate(inventario, start=1):
                 console.print(f"🍽[bold cyan] {idx}. [/bold cyan]{producto}")
    elif opcion == "4":
        #mostramos despedida
        console.print("👋[bold magenta] Gracias por visitar el inventario! [/bold magenta]")
        break
    else:
        #opcion invalida
        console.print("❌[bold red] Opción inválida! Por favor, intente de nuevo. [/bold red]")
    