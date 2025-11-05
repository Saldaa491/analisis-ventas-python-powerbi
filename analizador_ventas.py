import pandas as pd
import numpy as np
import os

class AnalizadorProductos:
    def __init__(self, ruta_archivo):
        self.ruta_archivo = ruta_archivo
        self.datos_originales = None
        self.datos_limpios = None
    
    def cargar_datos(self):
        try:
            if not os.path.exists(self.ruta_archivo):
                print(f"Error: No se encuentra el archivo {self.ruta_archivo}")
                return False
                
            self.datos_originales = pd.read_csv(self.ruta_archivo)
            print(f"Datos cargados: {len(self.datos_originales)} registros")
            return True
            
        except Exception as error:
            print(f"Error al cargar: {error}")
            return False
    
    def limpiar_datos(self):
        if self.datos_originales is None:
            print("Primero cargue los datos")
            return
        
        self.datos_limpios = self.datos_originales.copy()
        print("Limpiando datos...")
        
        duplicados = self.datos_limpios.duplicated().sum()
        self.datos_limpios = self.datos_limpios.drop_duplicates()
        print(f"Duplicados eliminados: {duplicados}")
        
        if 'Name' in self.datos_limpios.columns:
            filas_iniciales = len(self.datos_limpios)
            self.datos_limpios = self.datos_limpios.dropna(subset=['Name'])
            filas_eliminadas = filas_iniciales - len(self.datos_limpios)
            print(f"Sin nombre eliminados: {filas_eliminadas}")
        
        columnas_numericas = self.datos_limpios.select_dtypes(include=[np.number]).columns
        if len(columnas_numericas) > 0:
            self.datos_limpios[columnas_numericas] = self.datos_limpios[columnas_numericas].fillna(0)
        
        if 'Price' in self.datos_limpios.columns and 'Stock' in self.datos_limpios.columns:
            self.datos_limpios['Cantidad_Vendida'] = (self.datos_limpios['Stock'] * 0.3).astype(int)
            self.datos_limpios['Ingresos'] = self.datos_limpios['Price'] * self.datos_limpios['Cantidad_Vendida']
            print("Metricas de ventas calculadas")
        
        print(f"Limpieza completada: {len(self.datos_limpios)} registros")
    
    def generar_reporte(self):
        if self.datos_limpios is None:
            print("Primero limpie los datos")
            return
        
        print("\n" + "/"*50)
        print("Reporte de datos de productos ")
        print("/"*50)
        
        print(f"Total productos: {len(self.datos_limpios)}")
        
        if 'Name' in self.datos_limpios.columns:
            print(f"Productos unicos: {self.datos_limpios['Name'].nunique()}")
        
        if 'Category' in self.datos_limpios.columns:
            print(f"Categorias: {self.datos_limpios['Category'].nunique()}")
        
        if 'Price' in self.datos_limpios.columns:
            print(f"Precio promedio: ${self.datos_limpios['Price'].mean():,.2f}")
        
        if 'Stock' in self.datos_limpios.columns:
            print(f"Stock total: {self.datos_limpios['Stock'].sum():,}")
        
        if 'Ingresos' in self.datos_limpios.columns:
            print(f"Ingresos estimados: ${self.datos_limpios['Ingresos'].sum():,.2f}")
        
        print("\nMuestra de datos:")
        print(self.datos_limpios.head())


if __name__ == "__main__":
    print("Iniciando analisis...")
    
    ruta_archivo = r"C:\Users\USUARIO\Downloads\dataventas.csv.csv"
    
    if not os.path.exists(ruta_archivo):
        print("Archivo no encontrado")
    else:
        analizador = AnalizadorProductos(ruta_archivo)
        if analizador.cargar_datos():
            analizador.limpiar_datos()
            analizador.generar_reporte()