from database import create_tables
from patients import (
    create_patient,
    list_patients,
    search_patient,
    update_patient,
    delete_patient
)
from assistant import process_command
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def pause():
    input("\nPresione ENTER para continuar...")


def header():
    console.clear()

    console.print(
        Panel.fit(
            "[bold cyan]MEDIAGENT PRO[/bold cyan]\nSistema Clínico Inteligente",
            border_style="green"
        )
    )


def menu():
    header()

    console.print("[yellow]1.[/yellow] Registrar paciente")
    console.print("[yellow]2.[/yellow] Listar pacientes")
    console.print("[yellow]3.[/yellow] Buscar paciente")
    console.print("[yellow]4.[/yellow] Editar paciente")
    console.print("[yellow]5.[/yellow] Eliminar paciente")
    console.print("[yellow]6.[/yellow] Salir")
    console.print("[yellow]7.[/yellow] Asistente IA")


def register():
    header()
    console.print("[bold green]REGISTRAR PACIENTE[/bold green]\n")

    name = input("Nombre: ")
    document = input("Documento: ")
    age = int(input("Edad: "))
    phone = input("Teléfono: ")
    eps = input("EPS: ")

    ok = create_patient(name, document, age, phone, eps)

    if ok:
        console.print("\n[green]✅ Paciente registrado[/green]")
    else:
        console.print("\n[red]❌ Documento duplicado[/red]")

    pause()


def show_patients():
    header()

    patients = list_patients()

    table = Table(title="Pacientes Registrados")

    table.add_column("ID", style="cyan")
    table.add_column("Nombre", style="green")
    table.add_column("Documento")
    table.add_column("Edad")
    table.add_column("Teléfono")
    table.add_column("EPS")

    for p in patients:
        table.add_row(
            str(p[0]),
            p[1],
            p[2],
            str(p[3]),
            p[4],
            p[5]
        )

    console.print(table)

    pause()


def search():
    header()

    doc = input("Documento: ")

    p = search_patient(doc)

    if p:
        console.print("\n[green]Paciente encontrado[/green]")
        console.print(f"Nombre: {p[1]}")
        console.print(f"Edad: {p[3]}")
        console.print(f"Teléfono: {p[4]}")
        console.print(f"EPS: {p[5]}")
    else:
        console.print("\n[red]No encontrado[/red]")

    pause()


def edit():
    header()

    doc = input("Documento: ")

    p = search_patient(doc)

    if p:
        phone = input("Nuevo teléfono: ")
        eps = input("Nueva EPS: ")

        update_patient(doc, phone, eps)

        console.print("\n[green]Actualizado correctamente[/green]")
    else:
        console.print("\n[red]Paciente no existe[/red]")

    pause()


def remove():
    header()

    doc = input("Documento: ")

    p = search_patient(doc)

    if p:
        confirm = input("Seguro eliminar? (s/n): ")

        if confirm.lower() == "s":
            delete_patient(doc)
            console.print("\n[green]Eliminado[/green]")
    else:
        console.print("\n[red]No encontrado[/red]")

    pause()


def main():
    create_tables()

    while True:
        menu()

        option = input("\nSeleccione opción: ")

        if option == "1":
            register()

        elif option == "2":
            show_patients()

        elif option == "3":
            search()

        elif option == "4":
            edit()

        elif option == "5":
            remove()

        elif option == "6":
            break

        elif option == "7":
            assistant_mode()

def assistant_mode():
    while True:
        header()
        console.print("[bold cyan]MODO IA CONVERSACIONAL[/bold cyan]")
        console.print("Escribe 'salir' para volver\n")

        command = input("MEDIAGENT IA > ")

        if command.lower() == "salir":
            break

        process_command(command)
        pause()


main()