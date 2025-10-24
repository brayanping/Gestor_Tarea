# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_gestortareas.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(230, 110, 241, 271))
        self.btb_nuevoproyecto = QPushButton(self.widget)
        self.btb_nuevoproyecto.setObjectName(u"btb_nuevoproyecto")
        self.btb_nuevoproyecto.setGeometry(QRect(20, 20, 151, 24))
        self.btb_confirmacion = QPushButton(self.widget)
        self.btb_confirmacion.setObjectName(u"btb_confirmacion")
        self.btb_confirmacion.setGeometry(QRect(20, 70, 151, 24))
        self.btb_menasaje = QPushButton(self.widget)
        self.btb_menasaje.setObjectName(u"btb_menasaje")
        self.btb_menasaje.setGeometry(QRect(20, 120, 151, 24))
        self.btb_preferencia = QPushButton(self.widget)
        self.btb_preferencia.setObjectName(u"btb_preferencia")
        self.btb_preferencia.setGeometry(QRect(20, 170, 151, 24))
        self.btb_exportar = QPushButton(self.widget)
        self.btb_exportar.setObjectName(u"btb_exportar")
        self.btb_exportar.setGeometry(QRect(20, 220, 151, 24))
        self.labelPreferencias = QLabel(self.widget)
        self.labelPreferencias.setObjectName(u"labelPreferencias")
        self.labelPreferencias.setGeometry(QRect(30, 190, 151, 16))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        self.menuMenu = QMenu(self.menubar)
        self.menuMenu.setObjectName(u"menuMenu")
        self.menuHerramientas = QMenu(self.menubar)
        self.menuHerramientas.setObjectName(u"menuHerramientas")
        self.menuAyuda = QMenu(self.menubar)
        self.menuAyuda.setObjectName(u"menuAyuda")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMenu.menuAction())
        self.menubar.addAction(self.menuHerramientas.menuAction())
        self.menubar.addAction(self.menuAyuda.menuAction())

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btb_nuevoproyecto.setText(QCoreApplication.translate("MainWindow", u"Nuevo proyecto", None))
        self.btb_confirmacion.setText(QCoreApplication.translate("MainWindow", u"Confirmar accion", None))
        self.btb_menasaje.setText(QCoreApplication.translate("MainWindow", u"Centro de mensajes", None))
        self.btb_preferencia.setText(QCoreApplication.translate("MainWindow", u"Preferencias de usuario", None))
        self.btb_exportar.setText(QCoreApplication.translate("MainWindow", u"Exportar informe", None))
        self.labelPreferencias.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.menuMenu.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
        self.menuHerramientas.setTitle(QCoreApplication.translate("MainWindow", u"Herramientas", None))
        self.menuAyuda.setTitle(QCoreApplication.translate("MainWindow", u"Ayuda", None))
    # retranslateUi

