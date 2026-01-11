import sys
import random
from PyQt6 import QtWidgets
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush, QPaintEvent

from ui_class import Ui_MainWindow


class CanvasWidget(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.circles = []
        self.setStyleSheet("background-color: white;")

    def add_circle(self, circle):
        self.circles.append(circle)
        self.update()

    def paintEvent(self, event: QPaintEvent):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        for circle in self.circles:
            painter.setBrush(QBrush(circle['color']))
            painter.setPen(QPen(QColor(0, 0, 0), 1))
            painter.drawEllipse(
                circle['x'],
                circle['y'],
                circle['diameter'],
                circle['diameter']
            )

        painter.end()


class CircleDrawer(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        old_canvas = self.findChild(QtWidgets.QWidget, "canvasWidget")
        self.canvas = CanvasWidget(self)
        self.canvas.setObjectName("canvasWidget")

        layout = self.centralWidget().layout()
        if layout:
            for i in range(layout.count()):
                widget = layout.itemAt(i).widget()
                if widget and widget.objectName() == "canvasWidget":
                    layout.replaceWidget(widget, self.canvas)
                    widget.deleteLater()
                    break

        self.ui.drawButton.clicked.connect(self.add_circle)

        self.setWindowTitle("Circle Drawer with Random Colors")
        self.resize(600, 400)

    def add_circle(self):
        diameter = random.randint(20, 100)

        color = QColor(
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )

        max_x = max(0, self.canvas.width() - diameter)
        max_y = max(0, self.canvas.height() - diameter)

        if max_x > 0 and max_y > 0:
            x = random.randint(0, max_x)
            y = random.randint(0, max_y)

            self.canvas.add_circle({
                'x': x,
                'y': y,
                'diameter': diameter,
                'color': color
            })


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = CircleDrawer()
    window.show()
    sys.exit(app.exec())
