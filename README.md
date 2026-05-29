# transmisiónlolol

El proyecto está desarrollado principalmente en **Python 3** para el lado del servidor (PC con Linux) y utiliza **HTML5/JavaScript nativo** para el lado del cliente (Celular Redmi 12C).

### 1. Flask (Servidor Web y Streaming)
Se utiliza para transformar la PC en un servidor local capaz de transmitir datos en tiempo real al navegador del dispositivo móvil.
* `app.run(host='0.0.0.0', port=5000)`: Lanza el servidor en modo de escucha activa. El host `0.0.0.0` permite abrir el socket para aceptar conexiones de cualquier dispositivo dentro de la red local (Wi-Fi), mientras que el puerto `5000` actúa como el canal de comunicación dedicado.

### 2. OpenCV (`cv2`) (Procesamiento de Video)
Encargada de la manipulación eficiente de los fotogramas de la pantalla para reducir el consumo de ancho de banda en la red local.
* `cv2.resize(src, dsize)`: Reduce la matriz de píxeles de la captura de pantalla original a una resolución menor (ej. de 1080p a 720p). Con el objetivo de lograr tener una percepcion de mayor fluidez.
* `cv2.imencode('.jpg', img)`: Comprime la matriz de píxeles crudos en un búfer de bytes con formato JPEG, reduciendo el peso de cada fotograma en más de un 90% antes de ser enviado por el flujo de red.

### 3. PyAutoGUI (Control de Periféricos e Interrupciones del OS)
Actúa como el puente de hardware virtual en Linux, transformando las interacciones táctiles recibidas desde el celular en eventos reales del sistema operativo.
* `pyautogui.size()`: Obtiene la resolución exacta del monitor de la PC (ancho y alto en píxeles). Es fundamental para realizar el mapeo matemático (regla de tres) entre las coordenadas táctiles del celular y las de la pantalla de la computadora.
* `pyautogui.moveTo(x, y)`: Mueve el cursor del mouse de forma instantánea a las coordenadas calculadas.
* `pyautogui.click()`: Envía una interrupción de bajo nivel al servidor gráfico de Linux (X11/Wayland) para simular un click físico del mouse.

## Avances
* `v0.1`: Se logro transmitir la pantalla de la pantalla (Linux) en el celular. Pero no detecta los clicks.