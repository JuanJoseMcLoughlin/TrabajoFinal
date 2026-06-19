from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLabel, 
                             QTableWidget, QTableWidgetItem, QPushButton, QMessageBox, QHeaderView)
import conexion

class VistaVerEmbalaje(QWidget):
    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()        
      
        titulo = QLabel("Inventario de Embalajes")
        titulo.setStyleSheet("font-size : 20px; font-weight:bold; margin-bottom: 10px;")
        layout.addWidget(titulo)
        
       
        self.tabla = QTableWidget()
        
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["Tipo de Embalaje", "Stock", "Costo ($)", "Última Actualización"])
        
        #estira la tabla para que ocupe toda la ventana
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        layout.addWidget(self.tabla)
        
        # boton que carga o actualiza los cambios
        self.boton_refrescar = QPushButton("Actualizar Tabla")
        self.boton_refrescar.setStyleSheet("padding: 8px; font-weight: bold; background-color: #2ca02c; color: white;")
        self.boton_refrescar.clicked.connect(self.cargar_datos_en_tabla)
        layout.addWidget(self.boton_refrescar)
        
        self.setLayout(layout)
        
        
        self.cargar_datos_en_tabla()

    def cargar_datos_en_tabla(self):
        try:
            # traigo los datos de bd
            registros = conexion.obtener_todos_los_embalajes()
            
            # cuenta las filas
            self.tabla.setRowCount(len(registros))
            
            # llena la tabla celda por celda
            for numero_fila, fila_datos in enumerate(registros):
                for numero_columna, valor in enumerate(fila_datos):
                    item = QTableWidgetItem(str(valor))
                    self.tabla.setItem(numero_fila, numero_columna, item)
                    
        except Exception as error:
            QMessageBox.critical(self, "Error al cargar datos", f"No se pudo leer la base de datos: {error}")