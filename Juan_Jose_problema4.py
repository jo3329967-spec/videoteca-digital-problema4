def contar_titulos_filtrados(catalogo, umbral_calificacion, anio_limite):
    """Cuenta cuántos títulos del catálogo cumplen simultáneamente
    con la calificación mínima y el año límite de lanzamiento, y guarda
    los títulos que cumplen ambos criterios."""
    total_cumplen = 0
    titulos_cumplen = []

    for titulo, anio, calificacion, genero in catalogo:
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            total_cumplen += 1
            titulos_cumplen.append(titulo)

    return total_cumplen, titulos_cumplen


def main():
    # Matriz con 8 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia ficción"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["Oppenheimer", 2023, 8.4, "Drama"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Parasite", 2019, 8.5, "Suspenso"],
        ["La llegada", 2016, 7.9, "Ciencia ficción"],
        ["Wonka", 2023, 7.1, "Fantasía"],
        ["Past Lives", 2023, 7.8, "Romance"],
    ]

    umbral_calificacion = 8.0
    anio_limite = 2020

    total, titulos = contar_titulos_filtrados(
        catalogo_videoteca, umbral_calificacion, anio_limite
    )

    print(
        f"Total de títulos con calificación >= {umbral_calificacion} "
        f"y año >= {anio_limite}: {total}"
    )
    if titulos:
        print("Títulos que cumplen ambos criterios:")
        for titulo in titulos:
            print(f" - {titulo}")
    else:
        print("Ningún título cumplió ambos criterios.")


if __name__ == "__main__":
    main()