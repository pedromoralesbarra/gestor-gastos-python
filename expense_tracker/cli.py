from datetime import date, datetime
from uuid import uuid4

from expense_tracker.exporter import export_to_csv
from expense_tracker.models import Movement
from expense_tracker.reports import calculate_summary, expenses_by_category, filter_by_month
from expense_tracker.storage import load_movements, save_movements


def format_money(value: float) -> str:
    return f"${value:,.0f}".replace(",", ".")


def show_header() -> None:
    print("=" * 52)
    print("Gestor de gastos personales")
    print("=" * 52)
    print("Proyecto Python para registrar ingresos, gastos y reportes.")


def show_menu() -> None:
    print("\nMenu principal")
    print("1. Ver movimientos")
    print("2. Agregar ingreso")
    print("3. Agregar gasto")
    print("4. Ver resumen")
    print("5. Ver gastos por categoria")
    print("6. Filtrar por mes")
    print("7. Exportar CSV")
    print("8. Eliminar movimiento")
    print("9. Salir")


def pause() -> None:
    input("\nPresiona Enter para continuar...")


def ask_date() -> str:
    value = input("Fecha [YYYY-MM-DD] (Enter para hoy): ").strip()

    if not value:
        return date.today().isoformat()

    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        print("Fecha invalida. Se usara la fecha de hoy.")
        return date.today().isoformat()

    return value


def ask_amount() -> float | None:
    value = input("Monto: ").strip().replace(".", "").replace(",", ".")

    try:
        amount = float(value)
    except ValueError:
        print("Debes escribir un monto valido.")
        return None

    if amount <= 0:
        print("El monto debe ser mayor que cero.")
        return None

    return amount


def add_movement(movements: list[Movement], kind: str) -> None:
    print(f"\nNuevo {kind}")
    movement_date = ask_date()
    description = input("Descripcion: ").strip()
    category = input("Categoria: ").strip()
    amount = ask_amount()

    if not description or not category or amount is None:
        print("No se guardo el movimiento porque faltan datos.")
        return

    movements.append(
        Movement(
            id=uuid4().hex[:8],
            kind=kind,
            date=movement_date,
            description=description,
            category=category,
            amount=amount,
        )
    )
    save_movements(movements)
    print("Movimiento guardado.")


def show_movements(movements: list[Movement]) -> None:
    if not movements:
        print("\nNo hay movimientos registrados.")
        return

    print("\nMovimientos")
    print("-" * 72)
    for index, item in enumerate(movements, start=1):
        sign = "+" if item.kind == "ingreso" else "-"
        print(
            f"{index:>2}. {item.date} | {item.kind:<7} | "
            f"{item.category:<15} | {sign}{format_money(item.amount):>10} | "
            f"{item.description}"
        )


def show_summary(movements: list[Movement]) -> None:
    summary = calculate_summary(movements)

    print("\nResumen financiero")
    print(f"Ingresos: {format_money(summary['income'])}")
    print(f"Gastos:   {format_money(summary['expenses'])}")
    print(f"Saldo:    {format_money(summary['balance'])}")


def show_expenses_by_category(movements: list[Movement]) -> None:
    totals = expenses_by_category(movements)

    if not totals:
        print("\nNo hay gastos registrados.")
        return

    print("\nGastos por categoria")
    for category, total in totals.items():
        print(f"- {category}: {format_money(total)}")


def show_month_filter(movements: list[Movement]) -> None:
    year_month = input("\nMes [YYYY-MM]: ").strip()

    try:
        datetime.strptime(year_month, "%Y-%m")
    except ValueError:
        print("Formato invalido. Ejemplo correcto: 2026-05")
        return

    filtered = filter_by_month(movements, year_month)
    show_movements(filtered)
    show_summary(filtered)


def delete_movement(movements: list[Movement]) -> None:
    show_movements(movements)

    if not movements:
        return

    try:
        index = int(input("\nNumero de movimiento a eliminar: "))
    except ValueError:
        print("Debes escribir un numero.")
        return

    if index < 1 or index > len(movements):
        print("Ese movimiento no existe.")
        return

    removed = movements.pop(index - 1)
    save_movements(movements)
    print(f"Movimiento eliminado: {removed.description}")


def main() -> None:
    movements = load_movements()
    show_header()

    while True:
        show_menu()
        option = input("Elige una opcion: ").strip()

        if option == "1":
            show_movements(movements)
            pause()
        elif option == "2":
            add_movement(movements, "ingreso")
            pause()
        elif option == "3":
            add_movement(movements, "gasto")
            pause()
        elif option == "4":
            show_summary(movements)
            pause()
        elif option == "5":
            show_expenses_by_category(movements)
            pause()
        elif option == "6":
            show_month_filter(movements)
            pause()
        elif option == "7":
            path = export_to_csv(movements)
            print(f"Archivo exportado en: {path}")
            pause()
        elif option == "8":
            delete_movement(movements)
            pause()
        elif option == "9":
            print("Hasta luego.")
            break
        else:
            print("Opcion no valida.")
