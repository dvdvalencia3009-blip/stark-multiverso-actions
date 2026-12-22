from datetime import datetime, timezone

from multiverso import universos

with open("informe_multiverso.txt", "w", encoding="utf-8") as informe:
    informe.write("INFORME STARK-CI\n")
    informe.write("=========================\n")

    fecha = datetime.now(timezone.utc)
    informe.write(f"Fecha UTC: {fecha}\n\n")

    total = 0

    for universo, heroes in universos.items():
        informe.write(f"Universo: {universo}\n")

        for heroe in heroes:
            informe.write(f" - {heroe}\n")

        informe.write(f"Total: {len(heroes)}\n\n")
        total += len(heroes)

    informe.write("=========================\n")
    informe.write(f"TOTAL DE HEROES: {total}\n")

print("Informe generado correctamente.")
