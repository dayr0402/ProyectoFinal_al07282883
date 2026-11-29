# PROYECTO FINAL: SISTEMA CRUD CON TKINTER
# Nombre del sistema:
# Integrantes:

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import scrolledtext
import os


# ============================================================
#  CONFIGURACIÓN (Día 1)
# ============================================================
NOMBRE_SISTEMA = "To do list"
INTEGRANTES = "Dayana Cruz   al07282883"

FONDO = "white"
FONDO_GRIS = "#F2F2F2"
COLOR_TEXTO = "#000F08"
COLOR_BOTON = "#F9B9F2"
COLOR_BOTON_MOUSE = "#065A82"
COLOR_TEXTO_BOTON = "white"
COLOR_TITULOS = "#8E518D"

LETRA_TITULO = ("Trebuchet MS", 26, "bold")
LETRA_SUBTITULO = ("Trebuchet MS", 15, "bold")
LETRA_BOTON = ("Trebuchet MS", 13, "bold")
LETRA_NORMAL = ("Verdana", 11)

# Logo: archivo logo.png de 90 x 90 pixeles en la misma carpeta que este programa
ARCHIVO_LOGO = "logo.png"


# ============================================================
#  DATOS (Día 1)
#  Cada registro: [clave, nombre, categoría, precio, cantidad]
# ============================================================
CLAVE = 0
NOMBRE = 1
CATEGORIA = 2
PRECIO = 3
CANTIDAD = 4

PREFIJO_CLAVE = "TDL"

registros = [
    ["TDL001", "Actividad 1", "F.Programación", 100, 10],
    ["TDL002", "Actividad 2", "F.Programación", 100, 2],
    ["TDL003", "Actividad 3", "F.Programación", 100, 11],
    ["TDL004", "Actividad 4", "F.Programación", 100, 9],
    ["TDL005", "Actividad 5", "F.Programación", 100, 3],
    ["TDL006", "Entrega Día 1", "F.Programación", 100, 8],
    ["TDL007", "Entrega final", "F.Programación", 100, 10],
    ["TDL008", "Evidencia 1", "Inglés V", 100, 0],
    ["TDL009", "Evidencia 2", "Inglés V", 100, 7],
    ["TDL010", "Evidencia Final", "Inglés V", 100, 9],
]


# ============================================================
#  FUNCIONES DE APOYO (ya están listas)
# ============================================================

def mostrar(texto):
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.insert(tk.END, texto)
    area_resultados.config(state="disabled")


def generar_clave():
    numero_mayor = 0
    for registro in registros:
        numero = int(registro[CLAVE][len(PREFIJO_CLAVE):])
        if numero > numero_mayor:
            numero_mayor = numero
    return PREFIJO_CLAVE + str(numero_mayor + 1).zfill(3)


def buscar_posicion(clave_buscada):
    for posicion in range(len(registros)):
        if registros[posicion][CLAVE] == clave_buscada.upper():
            return posicion
    return -1


def etiqueta(contenedor, texto, fila):
    tk.Label(contenedor, text=texto, font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=fila, column=0, sticky="e", pady=4)


def caja_texto(contenedor, fila, ancho=25):
    caja = tk.Entry(contenedor, font=LETRA_NORMAL, width=ancho, bg="white", fg=COLOR_TEXTO,
                    insertbackground=COLOR_TEXTO, relief="solid", bd=1)
    caja.grid(row=fila, column=1, pady=4, padx=(6, 0))
    return caja


def boton(contenedor, texto, funcion, fila, columna):
    ttk.Button(contenedor, text=texto, style="Sistema.TButton", command=funcion).grid(row=fila, column=columna, pady=12, padx=6)


def nueva_ventanita(titulo):
    ventanita = tk.Toplevel(ventana)
    ventanita.title(titulo)
    ventanita.config(bg=FONDO_GRIS, padx=20, pady=20)
    ventanita.resizable(False, False)
    ventanita.grab_set()
    tk.Label(ventanita, text=titulo, font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).grid(row=0, column=0, columnspan=2, pady=(0, 12))
    return ventanita


# ============================================================
#  REGLAS DEL SISTEMA
# ============================================================

def es_numero_valido(texto):
    # Día 2: RS02
    #isdigit() revisa que el texto que pone el usuario sean números
    if texto.isdigit() and int(texto) > 0:
        return True
    return False

def texto_alerta(cantidad):
    # Día 1: RS08
    "Mensaje si el producto es 0, osea no hay tareas"
    if cantidad == 0:
        return "Tarea terminada"
    #Este mensaje es de alert que quedan 3 o menos productos
    if cantidad > 0 and cantidad <=3: 
        return "La tarea esta por terminarse"
    return ""


def cumple_regla_propia(registro):
    # Día 3: RS10
    return False


# ============================================================
#  BIENVENIDA
# ============================================================

def bienvenida():
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.tag_configure("titulo", font=("Trebuchet MS", 24, "bold"), foreground=COLOR_TITULOS, justify="center")
    area_resultados.tag_configure("centro", font=LETRA_NORMAL, foreground=COLOR_TEXTO, justify="center")
    area_resultados.insert(tk.END, "\nBienvenidos a " + NOMBRE_SISTEMA + "\n\n", "titulo")
    area_resultados.insert(tk.END, "Usa el menú de la izquierda para administrar los registros.\n", "centro")
    area_resultados.config(state="disabled")


# ============================================================
#  IMPRIMIR (Día 1)
# ============================================================

def imprimir():
    # Día 1: RS07 y RS08
    # mostrar("Día 1: aquí se muestra la tabla de registros.")
    # Este es el botón Inventario

    if len(registros) == 0:
        mostrar("No hay registros")
    else:
        texto = "CLAVE\tNombre\tCategoria\tPrecio\tCantidad\tAlerta\n"
        #Aquí empezamos el for para hacer el recorrido de todas las filas de los 10 productos que di de alta
        for registro in registros:
            texto = texto + registro[CLAVE] + "\t"
            texto = texto + registro[NOMBRE] + "\t"
            texto = texto + registro[CATEGORIA] + "\t"
            texto = texto + "" + str(registro[PRECIO]) + "\t"            #convierte el precio que es numero en texto para poder ponerlo aquí
            texto = texto + str(registro[CANTIDAD]) + "\t"                # convierte CANTIDAD que es numero a texto para poder ponerlo aqui tmb
            texto = texto + texto_alerta(registro[CANTIDAD]) + "\t" + "\n" # Aqui pongo el mensaje de alerta del producto y brinco reglon
        # Al final de la tabla voy a poner el Total de registros o productos que tengo y di de alta, que eran 10
        texto = texto + "\nTotal de registros: " + str(len(registros))
        mostrar(texto)   


# ============================================================
#  ALTAS (Día 2)
# ============================================================

def abrir_altas():
    ventanita = nueva_ventanita("Altas")

    clave_nueva = generar_clave()
    etiqueta(ventanita, "Clave:", 1)
    tk.Label(ventanita, text=clave_nueva, font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=1, column=1, sticky="w", pady=4, padx=(6, 0))

    etiqueta(ventanita, "Nombre:", 2)
    caja_nombre = caja_texto(ventanita, 2)

    etiqueta(ventanita, "Categoria:", 3)
    caja_categoria = caja_texto(ventanita, 3)

    etiqueta(ventanita, "Precio:", 4)
    caja_precio = caja_texto(ventanita, 4)

    etiqueta(ventanita, "Cantidad:", 5)
    caja_cantidad = caja_texto(ventanita, 5)

    def guardar():
        # Día 2: RS01, RS02 y RS03
        #mostrar("Día 2: aquí se guarda el registro.")

        nombre = caja_nombre.get().strip()
        categoria = caja_categoria.get().strip()
        precio = caja_precio.get().strip()
        cantidad = caja_cantidad.get().strip()

        #tenemos que llenar todos los campos si o si, no puede dejar de llenar nada
        if nombre == "" or categoria == "" or precio == "" or cantidad == "":
            messagebox.showerror("Error", "Debes llenar todos los campos", parent=ventanita)
        # precio R2
        elif not es_numero_valido(precio):
            messagebox.showerror("Error", "Cantidad mayor a cero", parent=ventanita)
        # RS03
        elif messagebox.askyesno("Confirmar", "Desea guardar " + clave_nueva + "?", prent=ventanita):
            registros.append([clave_nueva, nombre, categoria, int(precio), int(cantidad)])
            ventanita.destroy()
            imprimir()

    boton(ventanita, "Guardar", guardar, 10, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 10, 1)


# ============================================================
#  CONSULTAS (Día 2)
# ============================================================

def abrir_consultas():
    ventanita = nueva_ventanita("Consultas")

    etiqueta(ventanita, "Buscar:", 1)
    caja_busqueda = caja_texto(ventanita, 1)

    def buscar():
        # Día 2: RS06
        # mostrar("Día 2: aquí se muestran los resultados.")
        busqueda = caja_busqueda.get().strip() # Crear la variable busqueda y usar la funcion caja_busqueda
        texto = "Clave\tNombre\tCategoria\tPrecio\tCantidad\tAlerta\n"
        encontrados = 0
        # Crear un for para recorrer o revisar la tabla de los productos/registros y hacer la busqueda
        for registro in registros: 
            # usamos upper y lower para buscar mayusculas y minusculas
            if registro[CLAVE] == busqueda.upper() or registro[CATEGORIA].lower == busqueda.lower():
                texto = texto + registros[CLAVE] + "\t"
                texto = texto + registros[NOMBRE] + "\t"
                texto = texto + registros[CATEGORIA] + "\t"
                texto = texto + "$" + str(registros[PRECIO]) + "\t"    #convierte el precio que es numero en texto para poder ponerlo aquí
                texto = texto + str(registros[CANTIDAD]) + "\t"        # convierte CANTIDADmque es numero a texto para poder ponerlo aqui tmb
                texto = texto + texto_alerta(registro[CANTIDAD]) + "\t" + "\n" 
                encontrados = encontrados + 1                          # si encuentra algo se suma a la busqueda
        # Y si no encuentra nada? Vamos a poner este otro if al mismo nivel que el for
        if encontrados == 0:
            mostrar("No se encontro nada, intenta buscar otra cosa")
        else:
            mostrar(texto + "\nRegistros encontrados: " + str(encontrados))

        
        # esto se modifica se queda igual porque este botón es el que cierra la ventana de busca
        ventanita.destroy()

    boton(ventanita, "Buscar", buscar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  BAJAS (Día 3)
# ============================================================

def abrir_bajas():
    ventanita = nueva_ventanita("Bajas")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    def eliminar():
        # Día 3: RS04
        mostrar("Día 3: aquí se elimina el registro.")
        ventanita.destroy()

    boton(ventanita, "Eliminar", eliminar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  CAMBIOS (Día 3)
# ============================================================

def abrir_cambios():
    ventanita = nueva_ventanita("Cambios")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    campo_elegido = tk.IntVar(value=NOMBRE)
    opciones = [("Nombre", NOMBRE), ("Precio", PRECIO)]
    fila = 2
    for texto_opcion, numero_campo in opciones:
        tk.Radiobutton(ventanita, text=texto_opcion, variable=campo_elegido, value=numero_campo,
                       font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO, selectcolor="white",
                       activebackground=FONDO_GRIS).grid(row=fila, column=0, columnspan=2, sticky="w", padx=40)
        fila = fila + 1

    etiqueta(ventanita, "Nuevo valor:", 8)
    caja_nuevo = caja_texto(ventanita, 8, 20)

    def guardar_cambio():
        # Día 3: RS05
        mostrar("Día 3: aquí se guarda el cambio.")
        ventanita.destroy()

    boton(ventanita, "Guardar", guardar_cambio, 9, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 9, 1)


# ============================================================
#  SALIR (Día 3)
# ============================================================

def salir():
    # Día 3: RS09
    ventana.destroy()


# ============================================================
#  VENTANA PRINCIPAL (ya está lista)
# ============================================================

ventana = tk.Tk()
ventana.title(NOMBRE_SISTEMA)
ventana.geometry("1100x650")
ventana.config(bg=FONDO)

estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Sistema.TButton", font=LETRA_BOTON, background=COLOR_BOTON, foreground=COLOR_TEXTO_BOTON,
                 borderwidth=0, focuscolor=COLOR_BOTON, padding=(16, 8))
estilo.map("Sistema.TButton", background=[("active", COLOR_BOTON_MOUSE)])

encabezado = tk.Frame(ventana, bg=FONDO)
encabezado.pack(pady=15)

if os.path.exists(ARCHIVO_LOGO):
    imagen_logo = tk.PhotoImage(file=ARCHIVO_LOGO)
    ventana.iconphoto(False, imagen_logo)
    tk.Label(encabezado, image=imagen_logo, bg=FONDO).pack(side="left", padx=10)

tk.Label(encabezado, text=NOMBRE_SISTEMA, font=LETRA_TITULO, bg=FONDO, fg=COLOR_TITULOS).pack(side="left")

cuerpo = tk.Frame(ventana, bg=FONDO)
cuerpo.pack(fill="both", expand=True, padx=20)

menu = tk.Frame(cuerpo, bg=FONDO_GRIS, padx=15, pady=15)
menu.pack(side="left", fill="y")
tk.Label(menu, text="MENÚ", font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).pack(pady=(0, 10))

botones = [
    ("Altas", abrir_altas),
    ("Bajas", abrir_bajas),
    ("Cambios", abrir_cambios),
    ("Consultas", abrir_consultas),
    ("Imprimir", imprimir),
    ("Salir", salir),
]
for texto_boton, funcion in botones:
    ttk.Button(menu, text=texto_boton, style="Sistema.TButton", width=12, command=funcion).pack(pady=6)

area_resultados = scrolledtext.ScrolledText(cuerpo, font=LETRA_NORMAL, bg=FONDO, fg=COLOR_TEXTO, wrap="none",
                                            tabs=(80, 290, 400, 480, 550, 680), padx=10, pady=10)
area_resultados.pack(side="left", fill="both", expand=True, padx=(15, 0))

tk.Label(ventana, text=INTEGRANTES, font=("Verdana", 10), bg=FONDO, fg="gray").pack(pady=10)

bienvenida()
ventana.mainloop()
