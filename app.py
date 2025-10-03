import sys
from turtle import right
from PySide6.QtWidgets import (QApplication,QMainWindow,QWidget,QVBoxLayout,QSplitter,QPushButton,QSlider,QLabel,QFrame)
from PySide6.QtCore import Qt

from vtkmodules.qt.QVTKRenderWindowInteractor import QVTKRenderWindowInteractor
import vtkmodules.vtkRenderingOpenGL2
import vtkmodules.vtkInteractionStyle
from vtkmodules.vtkFiltersSources import vtkCubeSource
from vtkmodules.vtkRenderingCore import vtkRenderer,vtkActor,vtkPolyDataMapper

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Coolision")
        self.resize(1100,700)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        leftPanel = QWidget()
        leftLayout = QVBoxLayout(leftPanel)
        leftLayout.setContentsMargins(12,12,12,12)
        leftLayout.setSpacing(10)

        title = QLabel ("Controls")
        title.setStyleSheet("font-weight: 600;font-size: 16px;")
        leftLayout.addWidget(title)

        self.lblAngle = QLabel("Y Rotation: 0")
        self.sliderY = QSlider(Qt.Orientation.Horizontal)
        self.sliderY.setRange(0,360)
        self.sliderY.setSingleStep(1)
        self.sliderY.setValue(0)

        leftLayout.addWidget(self.lblAngle)
        leftLayout.addWidget(self.sliderY)

        self.btnResetCam = QPushButton("Reset Camera")
        leftLayout.addWidget(self.btnResetCam)

        leftLayout.addStretch(1)

        rightPanel = QFrame()
        rightLayout = QVBoxLayout(rightPanel)
        rightLayout.setContentsMargins(0,0,0,0)

        self.vtkWidget = QVTKRenderWindowInteractor(rightPanel)
        rightLayout.addWidget(self.vtkWidget)

        self.renderer = vtkRenderer()
        self.vtkWidget.GetRenderWindow().AddRenderer(self.renderer)
        self.interactor = self.vtkWidget.GetRenderWindow().GetInteractor()

        cube = vtkCubeSource()
        mapper = vtkPolyDataMapper()
        mapper.SetInputConnection(cube.GetOutputPort())

        self.Actor = vtkActor()
        self.Actor.SetMapper(mapper)
        self.Actor.GetProperty().SetColor(0.85,0.35,0.35)

        self.renderer.AddActor(self.Actor)
        self.renderer.SetBackground(0.10,0.10,0.12)
        self.renderer.ResetCamera()

        self.interactor.Initialize()
        self.vtkWidget.GetRenderWindow().Render()

        self.sliderY.valueChanged.connect(self.OnRotateY)
        self.btnResetCam.clicked.connect(self.OnResetCam)

        splitter.addWidget(leftPanel)
        splitter.addWidget(rightPanel)
        splitter.setStretchFactor(0,0)
        splitter.setStretchFactor(1,1)
        splitter.setSizes([250,850])

        self.setCentralWidget(splitter)

    def OnRotateY (self,angle : int):
        self.lblAngle.setText(f"Y Rotation: {angle}")
        self.Actor.SetOrientation(0,angle,0)
        self.vtkWidget.GetRenderWindow().Render()

    def OnResetCam(self):
        self.renderer.ResetCamera()
        self.vtkWidget.GetRenderWindow().Render()

def main():
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()