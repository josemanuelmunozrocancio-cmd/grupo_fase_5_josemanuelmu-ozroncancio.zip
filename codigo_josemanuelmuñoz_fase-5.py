"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 4: Catálogo de Videoteca Digital
"""

def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos de la matriz cumplen simultáneamente con:
    - Calificación mayor o igual al umbral definido.
    - Año de lanzamiento mayor o igual al año límite establecido.
    
    Parámetros:
        catalogo (list): Matriz con formato [Título, Año, Calificación, Género]
        umbral_calificacion (float): Calificación mínima requerida (1 a 10)
        anio_limite (int): Año mínimo de lanzamiento requerido
        
    Retorna:
        int: Cantidad total de títulos que cumplen ambos criterios.
    """
    contador = 0
    
    # Recorremos cada fila (título) dentro de la matriz catálogo
    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        
        # Lógica de negocio: ambas condiciones deben cumplirse (operador AND)
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            print(f"  [Cumple] {titulo} ({anio}) - Calificación: {calificacion} - Género: {genero}")
            
    return contador


def main():
    # 1. Matriz con al menos 7 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama Histórico"],
        ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Intensamente 2", 2024, 7.9, "Animación"],
        ["Parásitos", 2019, 8.5, "Suspenso"],
        ["Super Mario Bros: La Película", 2023, 7.0, "Aventura"]
    ]

    print("=== SISTEMA DE GESTIÓN - VIDEOTECA DIGITAL ===")
    print(f"Total de títulos registrados en el catálogo: {len(catalogo_videoteca)}\n")

    # 2. Definición de criterios (puedes dejarlos fijos o pedirlos por teclado)
    try:
        umbral_calificacion = float(input("Ingrese la calificación mínima requerida (1 a 10): "))
        anio_limite = int(input("Ingrese el año límite de lanzamiento (ej. 2023): "))
        
        if not (1 <= umbral_calificacion <= 10):
            print("Error: La calificación debe estar entre 1 y 10.")
            return

        print("\nEvaluando catálogo...")
        # 3. Llamado a la función modular
        total_cumplen = contar_titulos_destacados(catalogo_videoteca, umbral_calificacion, anio_limite)

        # 4. Salida requerida
        print("\n------------------------------------------------")
        print(f"RESULTADO FINAL: {total_cumplen} título(s) cumplen con calificación >= {umbral_calificacion} y año >= {anio_limite}.")
        print("------------------------------------------------")

    except ValueError:
        print("Error: Por favor ingrese valores numéricos válidos para la calificación y el año.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()