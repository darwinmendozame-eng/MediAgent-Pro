from patients import (
    create_patient,
    list_patients,
    search_patient,
    delete_patient,
    count_patients,
    last_patient,
    patients_over_age,
    count_by_eps
)

from reports import (
    export_patients_csv,
    export_patients_pdf
)
from rich.console import Console

console = Console()


def process_command(text):
    text_original = text
    text = text.lower().strip()

   # =====================================
    # REPORTES PDF
    # =====================================
    if (
        "reporte pdf" in text
        or "pdf pacientes" in text
        or "genera reporte pdf" in text
        or "crear pdf pacientes" in text
    ):
        file_name = export_patients_pdf()

        console.print(
            f"[green]PDF generado:[/green] {file_name}"
        )

    # =====================================
    # REPORTES CSV
    # =====================================
    elif (
        "reporte pacientes" in text
        or "exporta pacientes csv" in text
        or "reporte csv" in text
        or "genera reporte" in text
    ):
        file_name = export_patients_csv()

        console.print(
            f"[green]Reporte generado:[/green] {file_name}"
        )
    # =====================================
    # TOTAL PACIENTES
    # =====================================
    elif (
        "cuántos pacientes" in text
        or "cuantos pacientes" in text
        or "total pacientes" in text
    ):
        total = count_patients()
        console.print(
            f"[green]Total pacientes registrados:[/green] {total}"
        )

    # =====================================
    # ÚLTIMO PACIENTE
    # =====================================
    elif (
        "último paciente" in text
        or "ultimo paciente" in text
    ):
        p = last_patient()

        if p:
            console.print("[green]Último paciente:[/green]")
            console.print(f"Nombre: {p[1]}")
            console.print(f"Documento: {p[2]}")
        else:
            console.print("[yellow]No hay pacientes[/yellow]")

    # =====================================
    # MAYORES DE EDAD
    # =====================================
    elif "mayores de" in text:

        words = text.split()
        age = None

        for w in words:
            if w.isdigit():
                age = int(w)
                break

        if age is not None:

            rows = patients_over_age(age)

            if rows:
                console.print(
                    f"[green]Pacientes mayores de {age}:[/green]"
                )

                for p in rows:
                    console.print(
                        f"{p[1]} - {p[3]} años"
                    )
            else:
                console.print("[yellow]Sin resultados[/yellow]")

    # =====================================
    # EPS
    # =====================================
    elif (
        "de sura" in text
        or "tiene sura" in text
        or "pacientes sura" in text
    ):
        total = count_by_eps("Sura")

        console.print(
            f"[green]Pacientes de Sura:[/green] {total}"
        )

    # =====================================
    # LISTAR
    # =====================================
    elif (
        "listar pacientes" in text
        or "ver pacientes" in text
        or "mostrar pacientes" in text
        or "todos los pacientes" in text
    ):

        patients = list_patients()

        if not patients:
            console.print("[yellow]No hay pacientes[/yellow]")
        else:
            for p in patients:
                console.print(
                    f"{p[0]} | {p[1]} | {p[2]}"
                )

    # =====================================
    # ELIMINAR
    # =====================================
    elif (
        "eliminar" in text
        or "borrar" in text
    ):

        words = text.split()
        doc = None

        for w in words:
            if w.isdigit():
                doc = w
                break

        if doc:
            delete_patient(doc)
            console.print("[green]Paciente eliminado[/green]")
        else:
            console.print("[red]No detecté documento[/red]")

    # =====================================
    # BUSCAR
    # =====================================
    elif "paciente" in text:

        words = text.split()
        doc = None

        for w in words:
            if w.isdigit():
                doc = w
                break

        if doc:
            p = search_patient(doc)

            if p:
                console.print("[green]Paciente encontrado[/green]")
                console.print(f"Nombre: {p[1]}")
                console.print(f"Documento: {p[2]}")
                console.print(f"Edad: {p[3]}")
                console.print(f"Teléfono: {p[4]}")
                console.print(f"EPS: {p[5]}")
            else:
                console.print("[red]No encontrado[/red]")
        else:
            console.print("[red]No detecté documento[/red]")

    else:
        console.print("[yellow]No entendí la solicitud[/yellow]")
        console.print(text_original)