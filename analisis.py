"""
VISOR DE IMÁGENES - VERSIÓN ESPECÍFICA PARA TU CARPETA
Abre las imágenes que YA tienes en tu proyecto
"""

import os
import subprocess
import sys
from pathlib import Path

def encontrar_carpeta_proyecto():
    """
    Encuentra automáticamente tu carpeta de análisis con las imágenes
    """
    # Opción 1: Buscar desde la ubicación actual del script
    carpeta_actual = Path(__file__).parent
    
    # Nombres posibles de tu carpeta de proyecto
    nombres_posibles = [
        "ANALISIS-VENTAS-PYTHON-POWERBI",
        "analisis-ventas-python-powerbi", 
        "proyecto_ventas",
        "analisis_ventas"
    ]
    
    print("🔍 Buscando tu proyecto de análisis...")
    
    # Verificar si estamos ya en la carpeta correcta
    if any(nombre in str(carpeta_actual) for nombre in nombres_posibles):
        print(f"✅ Estamos en la carpeta del proyecto: {carpeta_actual}")
        return carpeta_actual
    
    # Buscar en carpetas hermanas
    for carpeta in carpeta_actual.parent.iterdir():
        if carpeta.is_dir() and any(nombre in carpeta.name.lower() for nombre in [
            "analisis", "ventas", "powerbi", "python"
        ]):
            print(f"✅ Encontrada carpeta relacionada: {carpeta}")
            return carpeta
    
    # Si no encontramos, usar la carpeta actual
    print(f"📁 Usando carpeta actual: {carpeta_actual}")
    return carpeta_actual

def buscar_imagenes_especificas(carpeta):
    """
    Busca específicamente las imágenes que sabemos que tienes
    """
    print("\n🖼️ Buscando tus imágenes conocidas...")
    
    # Las imágenes que sabemos que tienes según tu estructura
    imagenes_esperadas = [
        "ventas_por_categoria.png",
        "evolucion_ventas.jpeg", 
        "evolucion_ventas.jpg",
        "ventas_por_producto.png",
        "grafico_ventas.png"
    ]
    
    imagenes_encontradas = []
    
    for imagen_nombre in imagenes_esperadas:
        ruta_imagen = carpeta / imagen_nombre
        if ruta_imagen.exists():
            imagenes_encontradas.append(ruta_imagen)
            print(f"✅ ENCONTRADA: {imagen_nombre}")
        else:
            print(f"❌ No encontrada: {imagen_nombre}")
    
    # También buscar cualquier otra imagen en la carpeta
    extensiones_imagen = ['.png', '.jpg', '.jpeg', '.bmp', '.gif']
    for archivo in carpeta.iterdir():
        if archivo.is_file() and archivo.suffix.lower() in extensiones_imagen:
            if archivo not in imagenes_encontradas:
                imagenes_encontradas.append(archivo)
                print(f"✅ EXTRA: {archivo.name}")
    
    return imagenes_encontradas

def abrir_imagen(ruta_imagen):
    """
    Abre la imagen con el programa predeterminado
    """
    print(f"🚀 Abriendo: {ruta_imagen.name}")
    
    try:
        if sys.platform == "win32":  # Windows
            os.startfile(ruta_imagen)
            return True
        elif sys.platform == "darwin":  # Mac
            subprocess.call(["open", ruta_imagen])
            return True
        else:  # Linux
            subprocess.call(["xdg-open", ruta_imagen])
            return True
    except Exception as e:
        print(f"❌ Error al abrir: {e}")
        return False

def mostrar_menu_interactivo(imagenes, carpeta):
    """
    Muestra un menú bonito para elegir imágenes
    """
    print("\n" + "="*60)
    print("🎯 TUS IMÁGENES ENCONTRADAS - ELIGE UNA")
    print("="*60)
    
    if not imagenes:
        print("\n😔 No encontré imágenes en tu proyecto.")
        print("   Pero sé que deberías tener:")
        print("   • ventas_por_categoria.png")
        print("   • evolucion_ventas.jpeg")
        return None
    
    # Mostrar las imágenes encontradas
    for i, imagen in enumerate(imagenes, 1):
        tamaño = imagen.stat().st_size / 1024  # Tamaño en KB
        print(f"   {i}. 📊 {imagen.name} ({tamaño:.1f} KB)")
    
    # Opciones adicionales
    print(f"\n   {len(imagenes) + 1}. 📂 ABRIR TODAS LAS IMÁGENES")
    print(f"   {len(imagenes) + 2}. 📁 ABRIR CARPETA DEL PROYECTO")
    print(f"   {len(imagenes) + 3}. ❌ SALIR")
    
    try:
        opcion = int(input(f"\n👉 ¿Qué quieres ver? (1-{len(imagenes) + 3}): "))
        
        if 1 <= opcion <= len(imagenes):
            return imagenes[opcion - 1]
        elif opcion == len(imagenes) + 1:
            return "TODAS"
        elif opcion == len(imagenes) + 2:
            return "CARPETA"
        elif opcion == len(imagenes) + 3:
            return "SALIR"
        else:
            print("❌ Opción inválida")
            return None
    except ValueError:
        print("❌ Por favor ingresa un número")
        return None

def crear_reporte_ubicacion(carpeta, imagenes):
    """
    Crea un archivo de ayuda en el escritorio con la ubicación exacta
    """
    escritorio = Path.home() / "Desktop"
    archivo_ayuda = escritorio / "UBICACION_IMAGENES.txt"
    
    lista_imagenes = "\n".join([f"   • {img.name}" for img in imagenes])
    
    contenido = f"""
📋 REPORTE DE IMÁGENES - PROYECTO ANÁLISIS DE VENTAS

📍 UBICACIÓN EXACTA DE TU PROYECTO:
{carpeta}

🖼️ IMÁGENES ENCONTRADAS EN TU PROYECTO:
{lista_imagenes}

👀 CÓMO ACCEDER RÁPIDAMENTE:

MÉTODO 1 - EXPLORADOR DE ARCHIVOS:
1. Presiona Tecla WINDOWS + E
2. Copia y pega esta ruta en la barra superior:
   {carpeta}
3. Presiona ENTER

MÉTODO 2 - COMANDO RÁPIDO:
1. Presiona Tecla WINDOWS + R
2. Escribe: explorer "{carpeta}"
3. Presiona ENTER

MÉTODO 3 - DESDE PYTHON:
Ejecuta este programa nuevamente y elige las opciones del menú.

📞 PARA CUALQUIER PROBLEMA:
- Las imágenes SÍ existen en la carpeta mencionada
- Si no las ves, revisa que estés en la carpeta correcta
- Los nombres exactos están listados arriba

¡TUS GRÁFICOS DE VENTAS ESTÁN LISTOS PARA USAR! 📊
"""
    
    try:
        with open(archivo_ayuda, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"📄 Archivo de ayuda creado en el escritorio: {archivo_ayuda.name}")
        return archivo_ayuda
    except Exception as e:
        print(f"❌ No pude crear el archivo de ayuda: {e}")
        return None

# PROGRAMA PRINCIPAL
if __name__ == "__main__":
    print("="*70)
    print("🖼️  VISOR DE IMÁGENES - PROYECTO ANÁLISIS DE VENTAS")
    print("="*70)
    
    print("\nBuscando automáticamente tu proyecto...")
    
    # PASO 1: Encontrar la carpeta del proyecto
    carpeta_proyecto = encontrar_carpeta_proyecto()
    
    # PASO 2: Buscar imágenes específicas
    imagenes = buscar_imagenes_especificas(carpeta_proyecto)
    
    # PASO 3: Menú interactivo
    while True:
        opcion = mostrar_menu_interactivo(imagenes, carpeta_proyecto)
        
        if opcion is None:
            continue
        elif opcion == "SALIR":
            print("\n👋 ¡Hasta luego!")
            break
        elif opcion == "TODAS":
            print("\n🔄 Abriendo TODAS las imágenes...")
            for img in imagenes:
                abrir_imagen(img)
            input("\n✅ Todas las imágenes abiertas. Presiona ENTER para continuar...")
        elif opcion == "CARPETA":
            print("\n📂 Abriendo carpeta del proyecto...")
            abrir_imagen(carpeta_proyecto)
            input("\n✅ Carpeta abierta. Presiona ENTER para continuar...")
        else:
            # Es una imagen específica
            abrir_imagen(opcion)
            input("\n✅ Imagen abierta. Presiona ENTER para continuar...")
        
        # Preguntar si quiere hacer algo más
        print("\n" + "-"*50)
        continuar = input("¿Quieres ver otra imagen? (s/n): ").lower()
        if continuar != 's':
            print("👋 ¡Gracias por usar el visor!")
            break
    
    # Crear reporte final
    print("\n Creando reporte de ubicación...")
    crear_reporte_ubicacion(carpeta_proyecto, imagenes)
    
    print("\n" + "="*70)
    print(" PROCESO COMPLETADO")
    print("="*70)
    print(f"\n📍 Tus imágenes están en: {carpeta_proyecto}")
    print(f" Imágenes encontradas: {len(imagenes)}")
    print("\n Consejo: Guarda este programa en tu carpeta del proyecto")
    print("   para acceder fácilmente a tus imágenes siempre.")
    
    input("\nPresiona ENTER para cerrar...")