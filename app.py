import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_mainwindow import Ui_MainWindow  # Importa la clase generada

class MiniApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Mensaje en consola al arrancar
        print("La aplicación ha arrancado")

        # Conectar botón
        self.ui.pushButton.clicked.connect(self.cambiar_texto)

    def cambiar_texto(self):
        self.ui.label.setText("¡Texto cambiado al hacer clic!")
        print("Se ha hecho clic en el botón")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = MiniApp()
    ventana.show()
    sys.exit(app.exec())
