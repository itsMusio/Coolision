from PySide6.QtWidgets import QApplication, QSplitter
from PySide6.QtCore import Qt
import sys

app = QApplication(sys.argv)

s1 = QSplitter(Qt.Horizontal)              # ✅ works in PySide6
# s2 = QSplitter(Qt.Orientation.Horizontal)  # ✅ recommended, works in both

print("Created splitters successfully!")
