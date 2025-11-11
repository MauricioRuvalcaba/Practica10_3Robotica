                  // Instalar la Libreria ArduinoJson de Benoit
#include<ArduinoJson.h>

// Define el pin donde está conectado el potenciómetro (o sensor analógico).
// El pin 32 se refiere a un pin de entrada analógica, común en placas ESP32.
#define pot 32

void setup() {
  // Inicializa la comunicación serial a 115200 baudios.
  Serial.begin(115200);
}

void loop() {
  // Declara un objeto JSON estático (Documento JSON) en la memoria.
  // Se asignan 100 bytes de memoria ('StaticJsonDocument<100>') para almacenar el documento JSON.
  StaticJsonDocument<100> doc;

  // 1. Lectura y Mapeo del Sensor
  // analogRead(pot): Lee el valor de voltaje del pin 'pot' (A32).
  //                  El rango típico en muchos microcontroladores es de 0 a 4095 (para 12 bits, como el ESP32).
  // map(...): Re-escala el valor leído:
  //           - El rango de entrada que se espera del sensor es de 100 a 1000.
  //           - El rango de salida deseado (el valor 'a') es de 10 a 100.
  int a = map(analogRead(pot), 100, 1000, 10, 100);

  // 2. Creación del Documento JSON
  // Agrega un par clave-valor: La clave es "Labels" y el valor es la cadena "Sensor".
  doc["Labels"] = "Sensor";

  // Agrega otro par clave-valor: La clave es "Values" y el valor es el entero 'a' (el valor mapeado del sensor).
  doc["Values"] = a;
  
  // 3. Serialización y Envío
  // Convierte el objeto JSON 'doc' en una cadena de texto y lo envía por el puerto serial.
  // Ejemplo de salida: {"Labels":"Sensor","Values":55}
  serializeJson(doc, Serial);
  
  // Imprime un salto de línea. Esto es fundamental para separar cada mensaje JSON,
  // permitiendo que el script de Python lo lea como líneas de datos individuales.
  Serial.println();
  
  // Espera 1000 milisegundos (1 segundo) antes de repetir la lectura y el envío.
  delay(1000);
}