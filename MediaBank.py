import ipaddress
import re
import socket
import sys
import winreg
from subprocess import run

from ldap3 import Server, Connection
from ldap3.utils.conv import escape_filter_chars
from ping3 import ping
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QApplication, QHeaderView, QMainWindow, QTableWidgetItem

from Ui.Ui_MediaBank import Ui_MainWindow

LANMAN_SUB = "SOFTWARE\\Policies\\Microsoft\\Windows\\LanmanWorkstation"

r = run(["powershell", "-NoProfile", "-Command", "(Get-ADDomainController -Discover -Service PrimaryDC).HostName"], capture_output=True, text=True, shell=True)
dc_name = r.stdout.strip()
parts = dc_name.split(".")[1:]
base_dn = ",".join(f"dc={p}" for p in parts)


class MediaBank(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.lineEdit_users.returnPressed.connect(self.search)
        self.ui.pushButton_search.clicked.connect(self.search)
        self.ui.tableWidget.setColumnCount(2)
        self.ui.tableWidget.setHorizontalHeaderLabels(["Имя", "Подразделение"])
        self.ui.tableWidget.horizontalHeader().setDefaultAlignment(Qt.AlignLeft)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.ui.tableWidget.horizontalHeader().setStretchLastSection(True)
        self.ui.tableWidget.verticalHeader().setVisible(False)
        self.ui.tableWidget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.ui.tableWidget.clicked.connect(self.selected)
        self.ui.pushButton_ip.clicked.connect(self.get_ret)
        self._lanman_state = None
        self.ui.pushButton.clicked.connect(self.edit)

    def clear_enter(self):
        self.ui.tableWidget.setRowCount(0)
        self.ui.lineEdit_ip.clear()
        self.ui.lineEdit_ip.setEnabled(False)
        self.ui.pushButton_ip.setEnabled(False)
        self.ui.label_fqdn.clear()
        self.ui.label_status.clear()

    def clear_selected(self):
        self._lanman_state = None
        self.ui.pushButton.setText("")
        self.ui.pushButton.setEnabled(False)

    def search(self):
        self.clear_enter()
        self.clear_selected()
        query = escape_filter_chars(self.ui.lineEdit_users.text())
        if not query:
            return
        
        s = Server(dc_name, use_ssl=True)
        c = Connection(s, authentication="SASL", sasl_mechanism="GSSAPI", auto_bind=True)
        try:
            filters = "(objectCategory=person)(!(userAccountControl:1.2.840.113556.1.4.803:=2))"
            attr = ["cn", "canonicalName", "info"]
            search_filter = f"(&{filters}(|(cn=*{query}*)(info=*{query}*)(company=*{query}*)(department=*{query}*)(title=*{query}*)(physicalDeliveryOfficeName=*{query}*)(sAMAccountName=*{query}*)))"
            c.search(base_dn, search_filter, attributes=attr)
            for entry in c.entries:
                row = self.ui.tableWidget.rowCount()
                self.ui.tableWidget.insertRow(row)
                item = QTableWidgetItem(entry.cn.value)
                info = entry.info.value if entry.info else ""
                m = re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", str(info)) if info else None
                ip = m.group(0) if m else ""
                item.setData(Qt.UserRole, ip)
                self.ui.tableWidget.setItem(row, 0, item)
                dept = entry.canonicalName.value.split("/")[1]
                self.ui.tableWidget.setItem(row, 1, QTableWidgetItem(dept))
        finally:
            c.unbind()

    def selected(self):
        self.ui.lineEdit_ip.setEnabled(True)
        self.ui.pushButton_ip.setEnabled(True)
        item = self.ui.tableWidget.item(self.ui.tableWidget.currentRow(), 0)
        ip = item.data(Qt.UserRole) if item else ""
        if not ip:
            self.clear_selected()
            return
        self.ui.lineEdit_ip.setText(ip)
        self.get_ret()

    def get_ret(self):
        ip = self.ui.lineEdit_ip.text().strip()
        if not ip:
            return
        try:
            ipaddress.ip_address(ip)
        except ValueError:
            self.ui.label_status.setText("Некорректный IP")
            self.ui.label_status.setStyleSheet("color: red")
            self.clear_selected()
            return
        try:
            fqdn = socket.getfqdn(ip)
        except OSError:
            fqdn = ip
        if fqdn == ip or not fqdn:
            self.ui.label_fqdn.setText(ip)
            self.ui.label_status.clear()
            self.clear_selected()
            return
        self.ui.label_fqdn.setText(fqdn)
        try:
            alive = ping(ip, timeout=1)
        except OSError:
            alive = False
        if alive:
            self.ui.label_status.setText("В сети")
            self.ui.label_status.setStyleSheet("color: green")
            self.lanman()
        else:
            self.ui.label_status.setText("Не в сети")
            self.ui.label_status.setStyleSheet("color: red")
            self.clear_selected()

    def lanman(self):
        host = f"\\\\{self.ui.label_fqdn.text()}"
        connect = winreg.ConnectRegistry(host, winreg.HKEY_LOCAL_MACHINE)
        try:
            open_key = winreg.OpenKey(connect, LANMAN_SUB)
            val = winreg.QueryValueEx(open_key, "AllowInsecureGuestAuth")[0]
            self._lanman_state = bool(val)
            self.ui.pushButton.setText("Отключить" if val else "Включить")
        except FileNotFoundError:
            self._lanman_state = None
            self.ui.pushButton.setText("Не задано")
        self.ui.pushButton.setEnabled(True)

    def edit(self):
        host = f"\\\\{self.ui.label_fqdn.text()}"
        connect = winreg.ConnectRegistry(host, winreg.HKEY_LOCAL_MACHINE)
        open_key = winreg.CreateKeyEx(connect, LANMAN_SUB, 0, winreg.KEY_WRITE)
        new_val = 1 if self._lanman_state in (None, False) else 0
        winreg.SetValueEx(open_key, "AllowInsecureGuestAuth", None, winreg.REG_DWORD, new_val)
        self.lanman()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MediaBank()
    window.show()
    app.exec()
