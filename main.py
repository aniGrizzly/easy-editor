from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton,
    QVBoxLayout, QHBoxLayout, QListWidget, QLabel, QFileDialog
)
from PyQt5.QtCore import Qt
import os

from PIL import Image
from PyQt5.QtGui import QPixmap
from PIL import Image, ImageFilter

class ImageProcessor():
    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.save_dir = 'Modifield/'
        self.original_image = None
    def loadImage(self, filename):
        self.filename = filename
        image_path = os.path.join(workdir, filename)
        self.image = Image.open(image_path)
        self.original_image = self.image.copy()
    def showImage(self, path):
        pixmapimage = QPixmap(path)
        label_width, label_height = image.width(), image.height()
        scaled_pixmap = pixmapimage.scaled(label_width, label_height, Qt.KeepAspectRatio)
        image.setPixmap(scaled_pixmap)
        image.setVisible(True)
    def do_bw(self):
        self.image = self.image.convert('L')
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        image_path = os.path.join(path, self.filename)
        self.image.save(image_path)
    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
    def do_sharpen(self):
        self.image = self.image.filter(ImageFilter.SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
    def do_left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
    def do_right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
    def resetImage(self):
        self.image = self.original_image.copy()
        self.showImage(os.path.join(workdir, self.filename))


workimage = ImageProcessor()

workdir = ''

def showChosenImage():
    if lw_files.currentRow() >= 0:
        filename = lw_files.currentItem().text()
        workimage.loadImage(filename)
        image_path = os.path.join(workdir, workimage.filename)
        workimage.showImage(image_path)



def filter(files, extensions):
    result = []
    for file in files:
        for extension in extensions:
            if file.endswith(extension):
                result.append(file)
    return result

def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def showFilenameList():
    extensions = ['.png', '.jpg', '.jpeg', '.bmp', '.gif']
    chooseWorkdir()
    filenames = filter(os.listdir(workdir), extensions)

    lw_files.clear()
    for filename in filenames:
        lw_files.addItem(filename)

app = QApplication([])

win = QWidget()
win.setWindowTitle('Easy Editor')
win.resize(800, 600)

lw_files = QListWidget()
lw_files.currentRowChanged.connect(showChosenImage)


image = QLabel('Картинка')
image.setAlignment(Qt.AlignCenter)

btn_dir = QPushButton('Папка')
btn_dir.clicked.connect(showFilenameList)

btn_left = QPushButton('Влево')
btn_right = QPushButton('Вправо')
btn_miror = QPushButton('Зеркало')
btn_sharp = QPushButton('Резкость')
btn_bw = QPushButton('Ч/Б')
btn_clear = QPushButton('Сброс')

btn_bw.clicked.connect(workimage.do_bw)
btn_miror.clicked.connect(workimage.do_flip)
btn_sharp.clicked.connect(workimage.do_sharpen)
btn_left.clicked.connect(workimage.do_left)
btn_right.clicked.connect(workimage.do_right)
btn_clear.clicked.connect(workimage.resetImage)


row = QHBoxLayout()   
col1 = QVBoxLayout()   
col2 = QVBoxLayout()   
row_tools = QHBoxLayout()   


col1.addWidget(btn_dir)
col1.addWidget(lw_files)


col2.addWidget(image, stretch=1)
col2.addLayout(row_tools)


row_tools.addWidget(btn_left)
row_tools.addWidget(btn_right)
row_tools.addWidget(btn_miror)
row_tools.addWidget(btn_sharp)
row_tools.addWidget(btn_bw)
row_tools.addWidget(btn_clear)


row.addLayout(col1, stretch=1)
row.addLayout(col2, stretch=3)

win.setLayout(row)
win.show()
app.exec()
