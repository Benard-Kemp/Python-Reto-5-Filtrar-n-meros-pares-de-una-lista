def filtrar_pares(lista: list | None) -> list:
    """
    Filtra los números pares de una lista.

    Reglas:
    - None -> []
    - No list -> TypeError
    - Devuelve solo enteros pares
    - Mantiene el orden original
    """
    if lista is None:
        return []

    if not isinstance(lista, list):
        raise TypeError("El parámetro 'lista' debe ser una lista o None.")

    pares = []

    for valor in lista:
        if isinstance(valor, int) and valor % 2 == 0:
            pares.append(valor)

    return pares
