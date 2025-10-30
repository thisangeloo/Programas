import tkinter as tk
from tkinter import ttk
import argostranslate.package
import argostranslate.translate

# Instalar paquetes de idiomas si no están instalados
def instalar_modelos():
    available_packages = argostranslate.package.get_available_packages()
    for pkg in available_packages:
        if (pkg.from_code, pkg.to_code) in [('es', 'en'), ('en', 'es')]:
            argostranslate.package.install_from_path(pkg.download())

instalar_modelos()

# Crear ventana
ventana = tk.Tk()
ventana.title("Traductor Español-Inglés Offline")
ventana.geometry("500x300")

# Widgets
texto_entrada = tk.Text(ventana, height=5)
texto_entrada.pack(pady=10)

idioma_origen = ttk.Combobox(ventana, values=["es", "en"])
idioma_origen.set("es")
idioma_origen.pack()

def traducir():
    origen = idioma_origen.get()
    destino = "en" if origen == "es" else "es"
    texto = texto_entrada.get("1.0", tk.END).strip()
    resultado = argostranslate.translate.translate(texto, origen, destino)
    texto_salida.delete("1.0", tk.END)
    texto_salida.insert(tk.END, resultado)

boton = tk.Button(ventana, text="Traducir", command=traducir)
boton.pack(pady=5)

texto_salida = tk.Text(ventana, height=5)
texto_salida.pack(pady=10)

ventana.mainloop()