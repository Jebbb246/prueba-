from datos.repositorio import temperaturas


def analizar_temperaturas():
    maxima = max(temperaturas)
    minima = min(temperaturas)
    promedio = sum(temperaturas) / len(temperaturas)

    print("\nAnálisis Climático")
    print(f"Temperatura máxima: {maxima}°C")
    print(f"Temperatura mínima: {minima}°C")
    print(f"Temperatura promedio: {promedio:.2f}°C")