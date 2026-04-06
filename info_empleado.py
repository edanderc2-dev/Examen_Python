def datos_empleado(nombre, cargo, anios):
    print(f"El empleado {nombre} trabaja como {cargo} y tiene {anios} años de experiencia.")

    if anios > 5:
        print("Empleado con experiencia senior.")

nombre_input = input("Nombre: ")
cargo_input = input("Cargo: ")
anios_input = int(input("Años de experiencia: "))

datos_empleado(nombre_input, cargo_input, anios_input)