import random
import time

usuarios = []
prestadores = []
reseñas = []

cat_servicios = [
    ["ID", "Categoría", "Especialidad", "Nombre profesional", "Zona", "Estatus", "Precio"],
    [101, "Salud", "Médico general", "Dra. Ramírez", "CDMX - Centro", "Disponible", 500],
    [102, "Salud", "Fisioterapeuta", "María López", "CDMX - Norte", "Disponible", 700],
    [103, "Salud", "Geriatra", "Dr. González", "CDMX - Sur", "Disponible", 800],
    [104, "Transporte", "Vehículo adaptado", "Juan Pérez", "CDMX - Sur", "Disponible", 300],
    [105, "Bienestar", "Masajista", "Claudia Reyes", "CDMX - Centro", "Disponible", 450],
    [106, "Bienestar", "Cuidadores", "Carlos Gómez", "CDMX - Norte", "Disponible", 600],
    [107, "Bienestar", "Estilista", "Lucía Torres", "CDMX - Centro", "Disponible", 350]
]

usuario_actual = None

def guardar_datos():
    pass  # Simulación: no guardamos nada en archivos

def registro():
    print("\n📝 Registro de cuenta")
    tipo = input("¿Es usted (1) Usuario o (2) Prestador de servicio?: ")

    correo = input("Correo electrónico: ")
    nombre = input("Nombre completo: ")
    telefono = input("Teléfono: ")

    if tipo == "1":
        edad = input("Edad: ")
        direccion = input("Dirección: ")
        usuario = {
            'id_cliente': random.randint(10000, 99999),
            'nombre': nombre,
            'edad': edad,
            'direccion': direccion,
            'telefono': telefono,
            'correo': correo,
            'servicios_en_uso': []
        }
        usuarios.append(usuario)
        guardar_datos()
        print("✅ Usuario registrado exitosamente.")
    elif tipo == "2":
        categoria = input("Categoría (Salud, Transporte, Bienestar): ")
        especialidad = input("Especialidad: ")
        zona = input("Zona: ")
        precio = input("Precio: ")
        doc = input("Documento (licencia, cédula, etc.): ")

        prestador = {
            'id_prestador': random.randint(10000, 99999),
            'nombre': nombre,
            'telefono': telefono,
            'correo': correo,
            'categoria': categoria,
            'especialidad': especialidad,
            'zona': zona,
            'precio': precio,
            'documento': doc
        }
        prestadores.append(prestador)
        cat_servicios.append([random.randint(200, 999), categoria, especialidad, nombre, zona, "Disponible", int(precio)])
        guardar_datos()
        print("✅ Prestador registrado.")
    else:
        print("❌ Opción inválida.")

def iniciar_sesion():
    global usuario_actual
    identificador = input("Correo o teléfono: ")
    usuario = next((u for u in usuarios if u['correo'] == identificador or u['telefono'] == identificador), None)
    prestador = next((p for p in prestadores if p['correo'] == identificador or p['telefono'] == identificador), None)

    if usuario:
        usuario_actual = usuario
        print(f"Bienvenido, {usuario['nombre']}")
        return "usuario"
    elif prestador:
        usuario_actual = prestador
        print(f"Bienvenido, {prestador['nombre']}")
        return "prestador"
    else:
        print("Usuario no encontrado.")
        return None

def imprimir_catalogo(categoria=None):
    print("\nServicios disponibles:")
    for s in cat_servicios[1:]:
        if not categoria or s[1].lower() == categoria.lower():
            print(f"{s[0]} - {s[2]} con {s[3]} en {s[4]} - ${s[6]} ({s[5]})")

def solicitar_servicio():
    telefono = input("Teléfono o correo registrado: ")
    cliente = next((c for c in usuarios if c['telefono'] == telefono or c['correo'] == telefono), None)
    if not cliente:
        print("❌ No encontrado.")
        return

    categoria = input("Categoría (Salud, Transporte, Bienestar): ")
    imprimir_catalogo(categoria)

    id_servicio = input("ID del servicio a solicitar: ")
    for servicio in cat_servicios:
        if str(servicio[0]) == id_servicio and servicio[5] == "Disponible":
            confirmar = input(f"Confirmar pago por ${servicio[6]} (s/n)? ").lower()
            if confirmar == 's':
                servicio[5] = "Ocupado"
                cliente['servicios_en_uso'].append(id_servicio)
                print("✅ Servicio solicitado.")
            return
    print("❌ Servicio no disponible o ID inválido.")

def completar_servicio(usuarios, cat_servicios):
    print("Simulación: servicio marcado como completado.")

# Bucle principal simplificado
while True:
    print("\n1. Registrarse\n2. Iniciar sesión\n3. Salir")
    opcion = input("Opción: ")

    if opcion == "1":
        registro()
    elif opcion == "2":
        tipo = iniciar_sesion()
        if tipo == "usuario":
            while True:
                print("\n1. Ver catálogo\n2. Solicitar servicio\n3. Cerrar sesión")
                op = input("Opción: ")
                if op == "1":
                    imprimir_catalogo()
                elif op == "2":
                    solicitar_servicio()
                elif op == "3":
                    usuario_actual = None
                    break
        elif tipo == "prestador":
            print("📋 Servicios activos:")
            imprimir_catalogo()
            usuario_actual = None
    elif opcion == "3":
        print("Hasta pronto.")
        break
    else:
        print("Opción inválida.")