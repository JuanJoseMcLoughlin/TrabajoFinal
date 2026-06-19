import mysql.connector

def obtener_conexion():
    """Función auxiliar para no repetir los datos de conexión"""
    return mysql.connector.connect(
        host="localhost",
        user="los_pibes",
        password="SanMartin1023",
        database="sorisound"
    )

# para los embalajes 

def guardar_embalaje(datos):    
    conexion = obtener_conexion()
    cursor = conexion.cursor()    
    try:
        query = """
            INSERT INTO embalaje (tipo, stock, costo, fecha_ultima_actualizacion) 
            VALUES (%s, %s, %s, %s)
        """
        valores = (
            datos['tipo'], 
            datos['stock'], 
            datos['costo'], 
            datos['fecha']
        )        
        cursor.execute(query, valores)
        conexion.commit()
        return True
        
    except mysql.connector.Error as error:        
        raise error        
    finally:
        cursor.close()
        conexion.close()

def obtener_todos_los_embalajes():
    """Trae todas las filas de la tabla embalaje"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    try:
        query = "SELECT tipo, stock, costo, fecha_ultima_actualizacion FROM embalaje"
        cursor.execute(query)
        return cursor.fetchall() 
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_embalaje_por_tipo(tipo):
    """Trae los datos de un embalaje específico basado en su nombre/tipo"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "SELECT stock, costo FROM embalaje WHERE tipo = %s"
        cursor.execute(query, (tipo,))
        return cursor.fetchone() # Devuelve una tupla (stock, costo) o None
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def actualizar_embalaje(datos):
    """Actualiza stock, costo y fecha de un embalaje existente"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = """
            UPDATE embalaje 
            SET stock = %s, costo = %s, fecha_ultima_actualizacion = %s 
            WHERE tipo = %s
        """
        valores = (datos['stock'], datos['costo'], datos['fecha'], datos['tipo'])
        cursor.execute(query, valores)
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def eliminar_embalaje(tipo_embalaje):
    """Elimina un timpo de embalaje"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = """
            DELETE FROM embalaje
            WHERE tipo = %s
        """
        cursor.execute(query, (tipo_embalaje,))
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

# Para los tipos de items

def guardar_tipo_item(nombre_tipo):
    """Inserta un nuevo tipo de ítem en la base de datos"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "INSERT INTO tipo_item(tipo) VALUES (%s)"
        cursor.execute(query, (nombre_tipo,))
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_todos_los_tipos_item():
    """Trae todos los tipos de ítem registrados"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "SELECT tipo FROM tipo_item"
        cursor.execute(query)
        return cursor.fetchall()
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def borrar_tipo_item(tipo):
    """Borra el tipo de ítem pasado como parámetro"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = """DELETE FROM tipo_item WHERE tipo = %s """
        cursor.execute(query,(tipo,))
        conexion.commit()
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()


# Para los items

def guardar_item(datos_item):
    """Inserta un nuevo ítem en la base de datos"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = """
            INSERT INTO item (
                codigo_item, color, descripcion, peso, tipo_item, 
                ancho, largo, diametro, espesor, largo_tira_tubo, precio_materia_prima
            ) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        valores = (
            datos_item["codigo_item"],
            datos_item["color"],
            datos_item["descripcion"],
            datos_item["peso"],
            datos_item["tipo_item"],
            datos_item["ancho"],
            datos_item["largo"],
            datos_item["diametro"],
            datos_item["espesor"],
            datos_item["largo_tira_tubo"],
            datos_item["precio_materia_prima"]
        )
        
        
        cursor.execute(query, valores)
        conexion.commit()
        return True
        
    except mysql.connector.Error as error:
        conexion.rollback()
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_todos_los_codigos_item():
    conn = obtener_conexion()
    cursor = conn.cursor()
    cursor.execute("SELECT codigo_item FROM item")
    res = cursor.fetchall()
    cursor.close()
    conn.close()
    return res

def obtener_item_por_codigo(codigo):
    conn = obtener_conexion()
    cursor = conn.cursor()
    query = "SELECT codigo_item, color, descripcion, peso, tipo_item, ancho, largo, diametro, espesor, largo_tira_tubo, precio_materia_prima FROM item WHERE codigo_item = %s"
    cursor.execute(query, (codigo,))
    res = cursor.fetchone()
    cursor.close()
    conn.close()
    return res

def actualizar_item(d):
    conn = obtener_conexion()
    cursor = conn.cursor()
    try:
        query = """
            UPDATE item SET 
            color=%s, descripcion=%s, peso=%s, tipo_item=%s, ancho=%s, 
            largo=%s, diametro=%s, espesor=%s, largo_tira_tubo=%s, precio_materia_prima=%s 
            WHERE codigo_item=%s
        """
        valores = (d["color"], d["descripcion"], d["peso"], d["tipo_item"], d["ancho"], 
                   d["largo"], d["diametro"], d["espesor"], d["largo_tira_tubo"], 
                   d["precio_materia_prima"], d["codigo_item"])
        cursor.execute(query, valores)
        conn.commit()
        return True
    except Exception as e:
        print(e)
        return False
    finally:
        cursor.close()
        conn.close()


def obtener_todos_los_items_completo():
    #trae toda las filas y columnas
    conn = obtener_conexion()
    cursor = conn.cursor()
    try:
        query = """
            SELECT codigo_item, color, descripcion, peso, tipo_item, 
                   ancho, largo, diametro, espesor, largo_tira_tubo, precio_materia_prima 
            FROM item
        """
        cursor.execute(query)
        resultado = cursor.fetchall()
        return resultado
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conn.close()
        


def eliminar_item_por_codigo(codigo):
    """Borra un ítem de la tabla basándose en su clave primaria"""
    conn = obtener_conexion()
    cursor = conn.cursor()
    try:
        query = "DELETE FROM item WHERE codigo_item = %s"
        cursor.execute(query, (codigo,))
        conn.commit()
        return True
    except mysql.connector.Error as error:
        conn.rollback() 
        raise error
    finally:
        cursor.close()
        conn.close()


#para los procesos

def guardar_proceso(datos):    
    conexion = obtener_conexion()
    cursor = conexion.cursor()    
    try:
        query = """
            INSERT INTO proceso (tipo_proceso, costo, fecha) 
            VALUES (%s, %s, %s)
        """
        valores = (
            datos['tipo_proceso'], 
            datos['costo'], 
            datos['fecha']
        )        
        cursor.execute(query, valores)
        conexion.commit()
        return True
        
    except mysql.connector.Error as error:        
        raise error        
    finally:
        cursor.close()
        conexion.close()

def obtener_todos_los_tipos_proceso():
    """Trae una lista con todos los tipos de procesos únicos para el ComboBox"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "SELECT DISTINCT tipo_proceso FROM proceso"
        cursor.execute(query)
        return cursor.fetchall()
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_proceso_por_tipo(tipo_proceso):
    """Trae el costo del proceso seleccionado (el más reciente según la fecha)"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = """
            SELECT costo 
            FROM proceso 
            WHERE tipo_proceso = %s 
            ORDER BY fecha DESC 
            LIMIT 1
        """
        cursor.execute(query, (tipo_proceso,))
        return cursor.fetchone() # Devuelve una tupla (costo,) o None
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def actualizar_proceso(datos):
    """Actualiza el costo y la fecha del proceso basado en su tipo"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = """
            UPDATE proceso 
            SET costo = %s, fecha = %s 
            WHERE tipo_proceso = %s
        """
        valores = (datos['costo'], datos['fecha'], datos['tipo_proceso'])
        cursor.execute(query, valores)
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()


def obtener_todos_los_procesos_completo():
    """Trae todas las filas y columnas de la tabla proceso para listar en la tabla"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        # trae tipo, costo y fecha ordenados por fecha de forma descendente
        query = "SELECT tipo_proceso, costo, fecha FROM proceso ORDER BY fecha DESC"
        cursor.execute(query)
        return cursor.fetchall() 
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()


def eliminar_proceso_por_tipo(tipo_proceso):
    """Elimina todos los registros de un tipo de proceso específico"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = """
            DELETE FROM proceso
            WHERE tipo_proceso = %s
        """
        cursor.execute(query, (tipo_proceso,))
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        conexion.rollback()
        raise error
    finally:
        cursor.close()
        conexion.close()


def guardar_item_con_procesos(datos_item, lista_procesos):
    """Guarda el ítem y sus procesos asociados en una sola transacción"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        # 1. Iniciar transacción explícita
        conexion.start_transaction()
        
        # 2. Insertar el ítem
        query_item = """
            INSERT INTO item (
                codigo_item, color, descripcion, peso, tipo_item, 
                ancho, largo, diametro, espesor, largo_tira_tubo, precio_materia_prima
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        valores_item = (
            datos_item["codigo_item"], datos_item["color"], datos_item["descripcion"],
            datos_item["peso"], datos_item["tipo_item"], datos_item["ancho"],
            datos_item["largo"], datos_item["diametro"], datos_item["espesor"],
            datos_item["largo_tira_tubo"], datos_item["precio_materia_prima"]
        )
        cursor.execute(query_item, valores_item)
        
        # 3. Insertar las relaciones en item_proceso
        query_proceso = "INSERT INTO item_proceso (codigo_item, tipo_proceso) VALUES (%s, %s)"
        for proceso in lista_procesos:
            cursor.execute(query_proceso, (datos_item["codigo_item"], proceso))
            
        # 4. Si todo salió bien, confirmamos en la BD
        conexion.commit()
        return True
        
    except mysql.connector.Error as error:
        conexion.rollback() # Si falló un proceso o el ítem, se deshace TODO
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_procesos_por_codigo_item(codigo_item):
    """Trae una lista de strings con los procesos asociados a un ítem específico"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "SELECT tipo_proceso FROM item_proceso WHERE codigo_item = %s"
        cursor.execute(query, (codigo_item,))
        # Convertimos la lista de tuplas [(p1,), (p2,)] en una lista limpia de textos [p1, p2]
        return [fila[0] for fila in cursor.fetchall()]
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def actualizar_item_con_procesos(datos_item, lista_procesos):
    """Actualiza los datos del ítem y reescribe sus procesos usando una transacción"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        conexion.start_transaction()
        
        # 1. Actualizar los campos generales de la tabla 'item'
        query_update_item = """
            UPDATE item SET 
                color=%s, descripcion=%s, peso=%s, tipo_item=%s, ancho=%s, 
                largo=%s, diametro=%s, espesor=%s, largo_tira_tubo=%s, precio_materia_prima=%s 
            WHERE codigo_item=%s
        """
        valores_item = (
            datos_item["color"], datos_item["descripcion"], datos_item["peso"], 
            datos_item["tipo_item"], datos_item["ancho"], datos_item["largo"], 
            datos_item["diametro"], datos_item["espesor"], datos_item["largo_tira_tubo"], 
            datos_item["precio_materia_prima"], datos_item["codigo_item"]
        )
        cursor.execute(query_update_item, valores_item)
        
        # 2. Eliminar las asignaciones de procesos anteriores para este ítem
        query_delete_procesos = "DELETE FROM item_proceso WHERE codigo_item = %s"
        cursor.execute(query_delete_procesos, (datos_item["codigo_item"],))
        
        # 3. Insertar el nuevo listado de procesos seleccionados
        query_insert_proceso = "INSERT INTO item_proceso (codigo_item, tipo_proceso) VALUES (%s, %s)"
        for proceso in lista_procesos:
            cursor.execute(query_insert_proceso, (datos_item["codigo_item"], proceso))
            
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        conexion.rollback()
        raise error
    finally:
        cursor.close()
        conexion.close()


# para producto

def obtener_todos_los_embalajes_combo():
    """Trae solo los nombres de los embalajes para rellenar el ComboBox"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT tipo FROM embalaje")
        return cursor.fetchall()
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def guardar_producto_con_items(datos_producto, lista_items):
    """
    Guarda un producto y sus ítems asociados con sus respectivas cantidades.
    lista_items debe ser una lista de diccionarios: [{"codigo_item": "...", "cantidad": 4}, ...]
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        conexion.start_transaction()
        
        # 1. Insertar el Producto
        query_producto = """
            INSERT INTO producto (modelo, descripcion, color, embalaje) 
            VALUES (%s, %s, %s, %s)
        """
        valores_producto = (
            datos_producto["modelo"],
            datos_producto["descripcion"],
            datos_producto["color"],
            datos_producto["embalaje"]
        )
        cursor.execute(query_producto, valores_producto)
        
        # 2. Insertar las relaciones en producto_item con su cantidad
        query_item = """
            INSERT INTO producto_item (modelo, codigo_item, cantidad) 
            VALUES (%s, %s, %s)
        """
        for item in lista_items:
            cursor.execute(query_item, (datos_producto["modelo"], item["codigo_item"], item["cantidad"]))
            
        conexion.commit()
        return True
        
    except mysql.connector.Error as error:
        conexion.rollback()
        raise error
    finally:
        cursor.close()
        conexion.close()



def obtener_todos_los_modelos_producto():
    """Trae una lista con todos los modelos de productos registrados"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT modelo FROM producto")
        return cursor.fetchall()
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_producto_por_modelo(modelo):
    """Trae los datos básicos de un producto específico"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "SELECT modelo, descripcion, color, embalaje FROM producto WHERE modelo = %s"
        cursor.execute(query, (modelo,))
        return cursor.fetchone()
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_items_por_modelo_producto(modelo):
    """Trae los ítems asociados a un producto con sus cantidades"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "SELECT codigo_item, cantidad FROM producto_item WHERE modelo = %s"
        cursor.execute(query, (modelo,))
        return cursor.fetchall()  # Devuelve lista de tuplas [(codigo, cantidad), ...]
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()

def actualizar_producto_con_items(datos_producto, lista_items):
    """Actualiza el producto y reescribe sus ítems/cantidades en una transacción"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        conexion.start_transaction()
        
        # 1. Actualizar datos de la tabla 'producto'
        query_update = """
            UPDATE producto 
            SET descripcion = %s, color = %s, embalaje = %s 
            WHERE modelo = %s
        """
        valores_prod = (
            datos_producto["descripcion"],
            datos_producto["color"],
            datos_producto["embalaje"],
            datos_producto["modelo"]
        )
        cursor.execute(query_update, valores_prod)
        
        # 2. Eliminar relaciones anteriores en 'producto_item'
        query_delete = "DELETE FROM producto_item WHERE modelo = %s"
        cursor.execute(query_delete, (datos_producto["modelo"],))
        
        # 3. Insertar el nuevo listado de ítems con sus cantidades
        query_insert = "INSERT INTO producto_item (modelo, codigo_item, cantidad) VALUES (%s, %s, %s)"
        for item in lista_items:
            cursor.execute(query_insert, (datos_producto["modelo"], item["codigo_item"], item["cantidad"]))
            
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        conexion.rollback()
        raise error
    finally:
        cursor.close()
        conexion.close()

def obtener_todos_los_productos_completo():
    """Trae todas las filas y columnas de la tabla producto"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        query = "SELECT modelo, descripcion, color, embalaje FROM producto ORDER BY modelo"
        cursor.execute(query)
        return cursor.fetchall() 
    except mysql.connector.Error as error:
        raise error
    finally:
        cursor.close()
        conexion.close()


def eliminar_producto_por_modelo(modelo):
    """Elimina un producto y desvincula sus ítems asociados de forma segura"""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        conexion.start_transaction()
        
        # 1. Eliminar primero las relaciones de los ítems componentes
        query_items = "DELETE FROM producto_item WHERE modelo = %s"
        cursor.execute(query_items, (modelo,))
        
        # 2. Eliminar el producto maestro
        query_producto = "DELETE FROM producto WHERE modelo = %s"
        cursor.execute(query_producto, (modelo,))
        
        conexion.commit()
        return True
    except mysql.connector.Error as error:
        conexion.rollback()
        raise error
    finally:
        cursor.close()
        conexion.close()