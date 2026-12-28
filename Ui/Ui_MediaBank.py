# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MediaBank.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(870, 240)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.lineEdit_users = QLineEdit(self.centralwidget)
        self.lineEdit_users.setObjectName(u"lineEdit_users")
        self.lineEdit_users.setGeometry(QRect(10, 10, 341, 21))
        self.lineEdit_ip = QLineEdit(self.centralwidget)
        self.lineEdit_ip.setObjectName(u"lineEdit_ip")
        self.lineEdit_ip.setEnabled(False)
        self.lineEdit_ip.setGeometry(QRect(450, 10, 201, 21))
        self.pushButton_ip = QPushButton(self.centralwidget)
        self.pushButton_ip.setObjectName(u"pushButton_ip")
        self.pushButton_ip.setEnabled(False)
        self.pushButton_ip.setGeometry(QRect(660, 10, 201, 21))
        self.label_fqdn = QLabel(self.centralwidget)
        self.label_fqdn.setObjectName(u"label_fqdn")
        self.label_fqdn.setGeometry(QRect(450, 40, 201, 31))
        self.label_status = QLabel(self.centralwidget)
        self.label_status.setObjectName(u"label_status")
        self.label_status.setGeometry(QRect(660, 40, 201, 31))
        self.pushButton_search = QPushButton(self.centralwidget)
        self.pushButton_search.setObjectName(u"pushButton_search")
        self.pushButton_search.setGeometry(QRect(360, 10, 81, 21))
        self.label_lanman = QLabel(self.centralwidget)
        self.label_lanman.setObjectName(u"label_lanman")
        self.label_lanman.setGeometry(QRect(450, 80, 411, 41))
        self.label_lanman.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setEnabled(False)
        self.pushButton.setGeometry(QRect(450, 130, 411, 101))
        self.tableWidget = QTableWidget(self.centralwidget)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 40, 431, 191))
        MainWindow.setCentralWidget(self.centralwidget)
        QWidget.setTabOrder(self.lineEdit_users, self.pushButton_search)
        QWidget.setTabOrder(self.pushButton_search, self.tableWidget)
        QWidget.setTabOrder(self.tableWidget, self.lineEdit_ip)
        QWidget.setTabOrder(self.lineEdit_ip, self.pushButton_ip)
        QWidget.setTabOrder(self.pushButton_ip, self.pushButton)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MediaBank", None))
        self.lineEdit_ip.setText("")
        self.pushButton_ip.setText(QCoreApplication.translate("MainWindow", u"\u041e \u0441\u0438\u0441\u0442\u0435\u043c\u0435", None))
        self.label_fqdn.setText("")
        self.label_status.setText("")
        self.pushButton_search.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0438\u0441\u043a", None))
        self.label_lanman.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0435\u0431\u0435\u0437\u043e\u043f\u0430\u0441\u043d\u044b\u0435 \u0433\u043e\u0441\u0442\u0435\u0432\u044b\u0435 \u0432\u0445\u043e\u0434\u044b", None))
        self.pushButton.setText("")
    # retranslateUi

