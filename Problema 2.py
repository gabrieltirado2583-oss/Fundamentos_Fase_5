print("-------------------------------------------------")
print("                MENU PRINCIPAL            ") 
print("-------------------------------------------------")

# Hacemos la matriz
Matriz_del_menu=["\n nombre del producto", "Categoria", "precio base"]
Menu =[
      ["Pizza", "Entrada", 20000],
      ["Bandeja paisa", "Plato fuerte", 300000],
      ["papas fritas", "Pasabocas", 19500],
      ["Refresco", "bebida", 100000],
      ["Helado", "Postre", 15000],
      ["Chuleta de cerdo", "acompañamiento", 25000]
]


# Apicamos el dscuento de cada prodducto
def aplicar_descuento(producto, categoria_objetivo,  umbral_precio, porcentaje_descuento=15):
    # Desempaquetamos los valores de la lista producto
    nombre, categoria, precio_base = producto

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * (porcentaje_descuento/100)
        precio_final = precio_base - descuento
        print(f"descuento aplicado a {nombre}, precio final: {precio_final}")
        return precio_final
    else:
        print(f"no cumple con los requisitos. precio base: {precio_base}")
        return precio_base

# Definimos los umbrales de descuento por categoría
umbrales = {
    "Entrada": 55000,
    "Plato fuerte": 38000,
    "Pasabocas": 950000,
    "bebida": 400000,
    "Postre": 800000,
    "acompañamiento": 250000,
}

for item in Menu:
    # Extraemos la categoría del producto actual (está en el índice 1)
    categoria_actual = item[1]
    
    # Buscamos el umbral correspondiente en el diccionario
    umbral = umbrales.get(categoria_actual, 0)
    
    # Aplicamos el descuento y guardamos el resultado en el índice 2 (precio)
    item[2] = aplicar_descuento(item, categoria_actual, umbral)

    # Menu final realizado
print("\n-------- MENÚ FINAL ACTUALIZADO -----------")
for producto in Menu:
    print(f"Producto: {producto[0]} | Precio: ${producto[2]:,.2f}")
    