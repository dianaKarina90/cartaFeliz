import webbrowser
import os
import time

def lanzar_sorpresa():
    # Nombre del archivo que creaste arriba
    archivo = "index.html"
    
    # Obtenemos la ruta completa de donde está guardado el archivo
    ruta = os.path.abspath(archivo)
    
    print("Iniciando sistema de sorpresas...")
    time.sleep(2)
    print("Cargando amor y buenos deseos...")
    time.sleep(2)
    
    if os.path.exists(ruta):
        print("¡Abriendo tu regalo!")
        webbrowser.open(f"file://{ruta}")
    else:
        print("Error: No encontré el archivo 'carta.html'.")
        print("Asegúrate de que esté en la misma carpeta que este script.")

if __name__ == "__main__":
    lanzar_sorpresa()