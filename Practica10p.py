# -*- coding: utf-8 -*-
"""
Created on Sat Nov 8 19:19:27 2025

@author: maury
"""

import cv2                  # Importa OpenCV para mostrar la ventana de imagen.
import matplotlib.pyplot as plt # Importa Matplotlib para la generación de gráficos.
import numpy as np              # Importa NumPy para la manipulación de arrays de imágenes.
import serial                   # Importa PySerial para la comunicación con el puerto COM.
import json                     # Importa JSON para decodificar los datos entrantes.


lista = []                      # Inicializa una lista vacía para almacenar el historial de valores del sensor.
# Configura la conexión serial: Puerto "COM3" a 115200 baudios.
# Es fundamental que estos parámetros coincidan con la configuración del emisor (ej., Arduino).
puerto = serial.Serial("COM3",115200)

plt.ion()   # Activa el modo interactivo de Matplotlib. Es una buena práctica para gráficos en bucles.

while True:
    try:
        # 1. Lectura del Puerto Serial
        # Lee una línea de datos, la decodifica de bytes a string y elimina espacios/saltos de línea.
        linea = puerto.readline().decode().strip()
        if not linea:
            continue
            
        # 2. Procesamiento JSON y Almacenamiento
        # Convierte la línea serial (ej: '{"values": 45}') en un diccionario Python.
        objeto = json.loads(linea)
        print(objeto) 
        
        # Extrae el valor numérico bajo la clave "values".
        valor = objeto["values"]
        
        # Agrega el valor actual a la lista de historial.
        lista.append(valor)
        
        # Limita la lista para mostrar solo los últimos 5 valores (un "ventana deslizante").
        if len(lista) > 5:
            lista.pop(0) # Elimina el valor más antiguo de la lista.
            
        # 3. Configuración del Subplot (Múltiples Gráficos)
        # Crea una figura (el contenedor principal) y dos ejes (ax1 y bx1) en una disposición de 1 fila y 2 columnas.
        # figsize=(10,5) define el tamaño de la figura para una mejor visualización.
        figura, [ax1,bx1] = plt.subplots(1,2, figsize=(10,5))
        
        # 4. Gráfico 1: Gráfico de Barras (Historial)
        # Grafica las barras usando los valores almacenados en 'lista'. 
        # range(len(lista)) proporciona las posiciones X (0, 1, 2, ...) para cada barra.
        grafico = ax1.bar(range(len(lista)),(lista))
        ax1.set_ylim(0, 100)        # Fija el límite Y de 0 a 100 para estandarizar la visualización.
        
        # Etiquetado de Valores sobre las Barras
        # Itera sobre las barras generadas ('grafico') y sus valores correspondientes ('lista').
        for _graficos,_lista in zip(grafico,lista):
            # Posiciona el texto del valor encima de cada barra.
            ax1.text(_graficos.get_x() + _graficos.get_width() / 2,  # Centra el texto en X.
            _lista + 1,                                            # Coloca el texto un poco por encima del valor Y.
            str(_lista),                                           # El texto es el valor numérico.
            ha='center', va='bottom', fontsize=10, color='black') # Configura alineación y estilo.
            
        ax1.set_title("Gráfico de Barras (Últimas 5 Lecturas)")
            
        # 5. Gráfico 2: Gráfico de Pastel (Lectura Actual)
        valorNuevo = 100 - valor # Calcula el complemento del valor (asumiendo que el sensor es de 0 a 100).
        # Crea el gráfico de pastel en el eje bx1.
        bx1.pie([valor,valorNuevo],labels=["Valor","Restante"],
                 autopct="%1.1f%%") # Muestra el porcentaje con un decimal.
        bx1.set_title("Gráfico de Pastel de Lectura Actual")
        
        # 6. Conversión del Gráfico a Imagen OpenCV
        # Dibuja (renderiza) la figura completa (ambos gráficos) en el canvas de Matplotlib.
        figura.canvas.draw()
        
        # Convierte el buffer RGBA (Matplotlib) a un array NumPy.
        img = np.array(figura.canvas.buffer_rgba())
        
        # Convierte el espacio de color de RGBA (Matplotlib) a BGR (OpenCV).
        # Nota: En tu código anterior usaste RGB, aquí has usado RGBA. RGBA es más preciso 
        # si Matplotlib generó transparencia, aunque BGR es el formato estándar de OpenCV.
        img = cv2.cvtColor(img,cv2.COLOR_RGBA2BGR) 
        
        # Muestra la imagen generada en una ventana de OpenCV.
        cv2.imshow("Gráfico de barras",img)
        cv2.waitKey(1) # Espera 1ms para actualizar la ventana.
        
        plt.close(figura) # **Esencial:** Cierra la figura para liberar memoria en cada iteración.

        # 7. Control de Salida
        # Si se presiona 'q', sale del bucle.
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break    
            
    # 8. Manejo de Errores Específicos
    except json.JSONDecodeError:
            print("Error al decodificar JSON: la línea serial no era un formato JSON válido.")
    except Exception as e:
            print("Error inesperado:", e)
            break
            
# 9. Limpieza Final
puerto.close()          # Cierra la conexión serial.
cv2.destroyAllWindows() # Cierra todas las ventanas de OpenCV.