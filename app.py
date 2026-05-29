from flask import Flask, Response, request, render_template_string
import cv2
import numpy as np
import pyautogui
from mss import mss, MSS
import time
 
app = Flask(__name__)

anchopc, altopc = pyautogui.size()

def generar_pantalla():
    try:
        sct_instancia = MSS()
    except TypeError:
        sct_instancia = mss()

    with sct_instancia as sct:
        monitor = sct.monitors[1]
        while True:
            pantalla_ram = sct.grab(monitor)

            matriz_img = np.frombuffer(sct.grab(monitor).rgb, dtype=np.uint8)
            matriz_img = matriz_img.reshape((monitor["height"], monitor["width"], 3))
            
            fotograma = cv2.cvtColor(matriz_img, cv2.COLOR_RGB2BGR)
            fotograma_ligero = cv2.resize(fotograma, (800,600))

            suceso, b_encriptado = cv2.imencode('.jpg', fotograma_ligero, [int(cv2.IMWRITE_JPEG_QUALITY), 70])
            bytes_finales = b_encriptado.tobytes()

            yield(b'--frame\r\n'
                  b'Content-Type: image/jpeg\r\n\r\n' + bytes_finales + b'\r\n')


@app.route('/video_feed')
def video_feed():
    return Response(generar_pantalla(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/click')
def recibir_click():
    porcentaje_x= float(request.args.get('x', 0))
    porcentaje_y= float(request.args.get('y', 0))

    real_x = int(porcentaje_x * anchopc)
    real_y = int(porcentaje_y * altopc)

    pyautogui.moveTo(real_x, real_y)
    pyautogui.click()

    return "OK", 200


@app.route('/')
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
        <title>Conexiololol</title>
        <style>
            body { background: #000; margin: 0; padding: 0; overflow: hidden; text-align: center; }
            #pantalla { width: 100vw; height: 100vh; object-fit: contain; }
        </style>
    </head>
    <body>
        <img id="pantalla" src="/video_feed" alt="Pantalla de Linux">

        <script>
            const img = document.getElementById('pantalla');

            // Escuchamos cuando tocas la pantalla del celular
            img.addEventListener('click', function(e) {
                // Obtenemos las dimensiones de la imagen en el celular
                const rect = img.getBoundingClientRect();
                
                # Calculamos en qué porcentaje (de 0 a 1) tocaste la pantalla
                const clickX = (e.clientX - rect.left) / rect.width;
                const clickY = (e.clientY - rect.top) / rect.height;

                // Enviamos las coordenadas a Python usando una petición de fondo (Fetch)
                fetch(`/click?x=${clickX}&y=${clickY}`);
            });
        </script>
    </body>
    </html>
    """


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)