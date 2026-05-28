import json
import os
from flask import Flask, render_template, abort

app = Flask(__name__)

def cargar_datos_completos():
    ruta_json = os.path.join(app.root_path, 'contenido.json')
    with open(ruta_json, 'r', encoding='utf-8') as f:
        return json.load(f)

# 1. DASHBOARD GAMIFICADO (ORGANIZADO POR SECCIONES TIPO DUOLINGO)
@app.route('/')
@app.route('/learning')
def learning_dashboard():
    datos = cargar_datos_completos()
    niveles = datos['niveles']
    bloques_db = datos['bloques']
    
    # Construimos la estructura agrupada para la interfaz
    dashboard_data = {}
    for nivel_id, nivel_info in niveles.items():
        dashboard_data[nivel_id] = {
            'nombre': nivel_info['nombre'],
            'color': nivel_info['color'],
            'descripcion': nivel_info['descripcion'],
            'lista_bloques': []
        }
        for b_id in nivel_info['bloques']:
            # Validamos si el bloque ya tiene datos cargados en el JSON
            if b_id in bloques_db:
                dashboard_data[nivel_id]['lista_bloques'].append({
                    'id': b_id,
                    'titulo': bloques_db[b_id]['titulo'],
                    'disponible': True
                })
            else:
                # Si el bloque está en la lista pero no tiene contenido, se muestra bloqueado
                dashboard_data[nivel_id]['lista_bloques'].append({
                    'id': b_id,
                    'titulo': f"Bloque {b_id}: Próximamente",
                    'disponible': False
                })
                
    return render_template('learning.html', secciones=dashboard_data)

# 2. VISTA DEL BLOQUE CON SU TEORÍA Y MINI CUESTIONARIO
@app.route('/bloque/<int:bloque_id>')
def ver_bloque(bloque_id):
    datos = cargar_datos_completos()
    id_str = str(bloque_id)
    
    if id_str not in datos['bloques']:
        abort(404)
        
    bloque_info = datos['bloques'][id_str]
    return render_template('bloque.html', id=bloque_id, bloque=bloque_info)

# 3. VISTA DE ACERCA DE NOSOTROS
@app.route('/nosotros')
def acerca_de_nosotros():
    return render_template('nosotros.html')

# 4. VISTA DE CONTACTO
@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

if __name__ == '__main__':
    app.run(debug=True) 
