from PyQt5 import QtCore, QtGui, QtWidgets
from datetime import datetime

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1100, 800)
        MainWindow.setMinimumSize(QtCore.QSize(1100, 800))
        MainWindow.setMaximumSize(QtCore.QSize(1100, 800))
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.stackedWidget = QtWidgets.QStackedWidget(self.centralwidget)
        self.stackedWidget.setGeometry(QtCore.QRect(160, 100, 931, 651))
        self.stackedWidget.setStyleSheet("QStackedWidget{\n"
"    rgb(255, 255, 127)\n"
"}")
        self.stackedWidget.setObjectName("stackedWidget")
        self.Main = QtWidgets.QWidget()
        self.Main.setStyleSheet("QStackedWidget{\n"
"    rgb(255, 255, 127)\n"
"}")
        self.Main.setObjectName("Main")
        self.jumlah = QtWidgets.QLineEdit(self.Main)
        self.jumlah.setGeometry(QtCore.QRect(350, 110, 421, 51))
        self.jumlah.setObjectName("jumlah")
        self.Text_jumlah = QtWidgets.QLabel(self.Main)
        self.Text_jumlah.setGeometry(QtCore.QRect(150, 110, 161, 51))
        self.Text_jumlah.setMaximumSize(QtCore.QSize(191, 51))
        self.Text_jumlah.setStyleSheet("font: 63 20pt \"Bahnschrift SemiBold\";")
        self.Text_jumlah.setObjectName("Text_jumlah")
        self.comboBox = QtWidgets.QComboBox(self.Main)
        self.comboBox.setGeometry(QtCore.QRect(350, 320, 421, 31))
        self.comboBox.setObjectName("comboBox")
        self.comboBox.addItem("Pemasukan")
        self.comboBox.addItem("Pengeluaran")
        self.lineEdit = QtWidgets.QLineEdit(self.Main)
        self.lineEdit.setGeometry(QtCore.QRect(350, 180, 421, 51))
        self.lineEdit.setObjectName("lineEdit")
        self.Text_deskripsi = QtWidgets.QLabel(self.Main)
        self.Text_deskripsi.setGeometry(QtCore.QRect(150, 180, 161, 51))
        self.Text_deskripsi.setMaximumSize(QtCore.QSize(191, 51))
        self.Text_deskripsi.setStyleSheet("font: 63 20pt \"Bahnschrift SemiBold\";")
        self.Text_deskripsi.setObjectName("Text_deskripsi")
        self.dateEdit = QtWidgets.QDateEdit(self.Main)
        self.dateEdit.setGeometry(QtCore.QRect(350, 250, 421, 51))
        self.dateEdit.setStyleSheet("font: 75 8pt \"MS Shell Dlg 2\";\n"
"font: 10pt \"MS Shell Dlg 2\";")
        self.dateEdit.setObjectName("dateEdit")
        self.Text_tanggal = QtWidgets.QLabel(self.Main)
        self.Text_tanggal.setGeometry(QtCore.QRect(150, 250, 161, 51))
        self.Text_tanggal.setMaximumSize(QtCore.QSize(191, 51))
        self.Text_tanggal.setStyleSheet("font: 63 20pt \"Bahnschrift SemiBold\";")
        self.Text_tanggal.setObjectName("Text_tanggal")
        self.pushButton = QtWidgets.QPushButton(self.Main)
        self.pushButton.setGeometry(QtCore.QRect(490, 380, 121, 51))
        self.pushButton.setObjectName("pushButton")
        self.stackedWidget.addWidget(self.Main)
        self.Rekap = QtWidgets.QWidget()
        self.Rekap.setObjectName("Rekap")
        self.tabWidget = QtWidgets.QTabWidget(self.Rekap)
        self.tabWidget.setGeometry(QtCore.QRect(10, 160, 931, 461))
        self.tabWidget.setAutoFillBackground(False)
        self.tabWidget.setTabPosition(QtWidgets.QTabWidget.North)
        self.tabWidget.setTabShape(QtWidgets.QTabWidget.Triangular)
        self.tabWidget.setDocumentMode(True)
        self.tabWidget.setObjectName("tabWidget")
        self.tab_today = QtWidgets.QWidget()
        self.tab_today.setObjectName("tab_today")
        self.listWidget_today = QtWidgets.QListWidget(self.tab_today)
        self.listWidget_today.setGeometry(QtCore.QRect(0, 30, 901, 401))
        self.listWidget_today.setObjectName("listWidget_today")
        self.label_today = QtWidgets.QLabel(self.tab_today)
        self.label_today.setGeometry(QtCore.QRect(0, 10, 101, 16))
        self.label_today.setObjectName("label_today")
        self.hapus_today = QtWidgets.QPushButton(self.tab_today)
        self.hapus_today.setGeometry(QtCore.QRect(800, 0, 93, 28))
        self.hapus_today.setObjectName("hapus_today")
        self.tabWidget.addTab(self.tab_today, "")
        
        self.tab_all = QtWidgets.QWidget()
        self.tab_all.setObjectName("tab_all")
        self.listWidget_all = QtWidgets.QListWidget(self.tab_all)
        self.listWidget_all.setGeometry(QtCore.QRect(0, 30, 901, 401))
        self.listWidget_all.setObjectName("listWidget_all")
        self.label_all = QtWidgets.QLabel(self.tab_all)
        self.label_all.setGeometry(QtCore.QRect(0, 10, 101, 16))
        self.label_all.setObjectName("label_all")
        self.hapus_all = QtWidgets.QPushButton(self.tab_all)
        self.hapus_all.setGeometry(QtCore.QRect(800, 0, 93, 28))
        self.hapus_all.setObjectName("hapus_all")
        self.tabWidget.addTab(self.tab_all, "")
        
        self.label_2 = QtWidgets.QLabel(self.Rekap)
        self.label_2.setGeometry(QtCore.QRect(370, 40, 251, 91))
        self.label_2.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"font: 63 20pt \"Bahnschrift SemiBold\";")
        self.label_2.setObjectName("label_2")
        self.stackedWidget.addWidget(self.Rekap)
        self.keinginan = QtWidgets.QWidget()
        self.keinginan.setObjectName("keinginan")
        self.tableView_2 = QtWidgets.QTableView(self.keinginan)
        self.tableView_2.setGeometry(QtCore.QRect(20, 240, 901, 401))
        self.tableView_2.setObjectName("tableView_2")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.keinginan)
        self.lineEdit_2.setGeometry(QtCore.QRect(310, 80, 331, 41))
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.lineEdit_3 = QtWidgets.QLineEdit(self.keinginan)
        self.lineEdit_3.setGeometry(QtCore.QRect(310, 140, 331, 41))
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.pushButton_2 = QtWidgets.QPushButton(self.keinginan)
        self.pushButton_2.setGeometry(QtCore.QRect(430, 190, 93, 41))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_3 = QtWidgets.QPushButton(self.keinginan)
        self.pushButton_3.setGeometry(QtCore.QRect(830, 200, 93, 28))
        self.pushButton_3.setObjectName("pushButton_3")
        self.label_3 = QtWidgets.QLabel(self.keinginan)
        self.label_3.setGeometry(QtCore.QRect(140, 80, 141, 41))
        self.label_3.setStyleSheet("font: 63 12pt \"Bahnschrift SemiBold\";")
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(self.keinginan)
        self.label_4.setGeometry(QtCore.QRect(140, 140,  141, 41))
        self.label_4.setStyleSheet("font: 63 12pt \"Bahnschrift SemiBold\";")
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.keinginan)
        self.label_5.setGeometry(QtCore.QRect(420, 10, 121, 41))
        self.label_5.setStyleSheet("font: 63 16pt \"Bahnschrift SemiBold\";")
        self.label_5.setObjectName("label_5")
        self.listWidget_keinginan = QtWidgets.QListWidget(self.keinginan)
        self.listWidget_keinginan.setGeometry(QtCore.QRect(20, 240, 901, 401))
        self.listWidget_keinginan.setObjectName("listWidget_keinginan")
        self.stackedWidget.addWidget(self.keinginan)
        self.pushButton_home = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_home.setGeometry(QtCore.QRect(10, 180, 151, 71))
        self.pushButton_home.setStyleSheet("QPushButton {\n"
"    font: 63 12pt \"Bahnschrift SemiBold\";\n"
"    border: none;\n"
"    background: transparent;\n"
"}\n"
"")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("C:\TUBES\icon\Dashboard.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_home.setIcon(icon)
        self.pushButton_home.setIconSize(QtCore.QSize(50, 50))
        self.pushButton_home.setObjectName("pushButton_home")
        self.pushButton_rekap = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_rekap.setGeometry(QtCore.QRect(10, 310, 131, 71))
        self.pushButton_rekap.setStyleSheet("QPushButton {\n"
"    font: 63 12pt \"Bahnschrift SemiBold\";\n"
"    border: none;\n"
"    background: transparent;\n"
"}\n"
"")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("C:\TUBES\icon\data.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_rekap.setIcon(icon1)
        self.pushButton_rekap.setIconSize(QtCore.QSize(50, 50))
        self.pushButton_rekap.setObjectName("pushButton_rekap")
        self.pushButton_keinginan = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_keinginan.setGeometry(QtCore.QRect(10, 450, 141, 61))
        self.pushButton_keinginan.setStyleSheet("QPushButton {\n"
"    font: 63 12pt \"Bahnschrift SemiBold\";\n"
"    border: none;\n"
"    background: transparent;\n"
"}\n"
"")
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("C:\TUBES\icon\Keinginan.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_keinginan.setIcon(icon2)
        self.pushButton_keinginan.setIconSize(QtCore.QSize(50, 50))
        self.pushButton_keinginan.setObjectName("pushButton_keinginan")
        self.TaskBar = QtWidgets.QLabel(self.centralwidget)
        self.TaskBar.setGeometry(QtCore.QRect(0, 0, 161, 751))
        self.TaskBar.setStyleSheet("QLabel {\n"
"    color: black;  /* Warna teks */\n"
"    font: bold 16pt \"Arial\";  /* Set font */\n"
"    text-shadow: 5px 5px 4px rgba(0, 0, 0, 0.5);  /* Menambahkan bayangan */\n"
"    background-color: rgb(0, 170, 0);\n"
"}\n"
"")
        self.TaskBar.setText("")
        self.TaskBar.setObjectName("TaskBar")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(360, 10, 451, 71))
        self.label.setStyleSheet("font: 63 28pt \"Bahnschrift SemiBold\";")
        self.label.setObjectName("label")
        self.background_judul = QtWidgets.QLabel(self.centralwidget)
        self.background_judul.setGeometry(QtCore.QRect(150, 0, 951, 101))
        self.background_judul.setStyleSheet("QLabel {\n"
"    background-color: white;\n"
"}\n"
"")
        self.background_judul.setText("")
        self.background_judul.setObjectName("background_judul")
        self.background_judul.raise_()
        self.TaskBar.raise_()
        self.stackedWidget.raise_()
        self.pushButton_home.raise_()
        self.pushButton_rekap.raise_()
        self.pushButton_keinginan.raise_()
        self.label.raise_()
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1100, 26))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.stackedWidget.setCurrentIndex(0)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.pushButton.clicked.connect(self.add_data)
        self.hapus_today.clicked.connect(self.delete_today_data) 
        self.hapus_all.clicked.connect(self.delete_all_data) 
        self.load_data() 
        self.pushButton_2.clicked.connect(self.add_keinginan) 
        self.pushButton_3.clicked.connect(self.delete_keinginan)
        self.load_keinginan() 

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("Finance Management", "Finance Management"))
        self.Text_jumlah.setText(_translate("MainWindow", "Nominal  :"))
        self.Text_deskripsi.setText(_translate("MainWindow", "Deskripsi :"))
        self.Text_tanggal.setText(_translate("MainWindow", "Tanggal   :"))
        self.pushButton.setText(_translate("MainWindow", "Tambah"))
        self.label_today.setText(_translate("MainWindow", "Daftar Rekap Hari Ini : "))
        self.hapus_today.setText(_translate("MainWindow", "Hapus"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_today), _translate("MainWindow", "Hari Ini"))
        self.label_all.setText(_translate("MainWindow", "Daftar Rekap Semua : "))
        self.hapus_all.setText(_translate("MainWindow", "Hapus"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_all), _translate("MainWindow", "Semua"))
        self.label_2.setText(_translate("MainWindow", "Rekap Keuangan"))
        self.pushButton_2.setText(_translate("MainWindow", "Tambah"))
        self.pushButton_3.setText(_translate("MainWindow", "Hapus"))
        self.label_3.setText(_translate("MainWindow", "Nama Barang :"))
        self.label_4.setText(_translate("MainWindow", "Harga Barang :"))
        self.label_5.setText(_translate("MainWindow", "Keinginan"))
        self.pushButton_home.setText(_translate("MainWindow", "Dasboard"))
        self.pushButton_rekap.setText(_translate("MainWindow", "Rekap"))
        self.pushButton_keinginan.setText(_translate("MainWindow", "Keinginan"))
        self.label.setText(_translate("MainWindow", "Finance Management"))

        self.pushButton_home.clicked.connect(self.show_home)
        self.pushButton_rekap.clicked.connect(self.show_rekap)
        self.pushButton_keinginan.clicked.connect(self.show_keinginan)

    def show_home(self):
        self.stackedWidget.setCurrentIndex(0)

    def show_rekap(self):
        self.stackedWidget.setCurrentIndex(1)

    def show_keinginan(self):
        self.stackedWidget.setCurrentIndex(2)


    def format_rupiah(self, nominal):
        return "Rp{:,.0f}".format(int(nominal))

    def add_data(self):
        nominal = self.jumlah.text()
        deskripsi = self.lineEdit.text()
        tanggal = self.dateEdit.date().toString("yyyy-MM-dd")  
        tipe = self.comboBox.currentText()

        if nominal and deskripsi and tanggal:
            data = f"{tanggal} | {tipe} | {self.format_rupiah(nominal)} | {deskripsi}\n"
            with open("rekap.txt", "a") as file:
                file.write(data)
            self.jumlah.clear()
            self.lineEdit.clear()
            self.load_data()


    def load_data(self):
        self.listWidget_today.clear()
        self.listWidget_all.clear()

        today = datetime.now().date()
        today_str = today.strftime("%Y-%m-%d")

        try:
            with open("rekap.txt", "r") as file:
                for line in file:
                    line = line.strip()
                    if line:
                        self.listWidget_all.addItem(line)

                        date_str = line.split('|')[0].strip()

                        if date_str == today_str:
                            self.listWidget_today.addItem(line)
        except FileNotFoundError:
            pass

        
    def delete_today_data(self):
        selected_item = self.listWidget_today.currentItem()
        if selected_item:
            item_text = selected_item.text()
            self.listWidget_today.takeItem(self.listWidget_today.row(selected_item))
            self.delete_from_file(item_text)
            self.load_data()

    def delete_all_data(self):
        selected_item = self.listWidget_all.currentItem()
        if selected_item:
            item_text = selected_item.text()
            self.listWidget_all.takeItem(self.listWidget_all.row(selected_item))
            self.delete_from_file(item_text)
            self.load_data()

    def delete_from_file(self, text_to_delete):
        try:
            with open("rekap.txt", "r") as file:
                lines = file.readlines()
            with open("rekap.txt", "w") as file:
                for line in lines:
                    if line.strip() != text_to_delete.strip():
                        file.write(line)
        except FileNotFoundError:
            pass


    def add_keinginan(self):
        nama_barang = self.lineEdit_2.text()
        harga_barang = self.lineEdit_3.text()

        if nama_barang and harga_barang:
            data = f"{nama_barang} | {self.format_rupiah(harga_barang)}\n"
            with open("keinginan.txt", "a") as file:
                file.write(data)
            self.lineEdit_2.clear()
            self.lineEdit_3.clear()
            self.load_keinginan()

    def load_keinginan(self):
        self.listWidget_keinginan.clear()
        try:
            with open("keinginan.txt", "r") as file:
                for line in file:
                    line = line.strip()
                    self.listWidget_keinginan.addItem(line)
        except FileNotFoundError:
            pass  

    def delete_keinginan(self):
        selected_item = self.listWidget_keinginan.currentItem()
        if selected_item:
            item_text = selected_item.text()
            self.listWidget_keinginan.takeItem(self.listWidget_keinginan.row(selected_item))
            self.update_keinginan_file()

    def update_keinginan_file(self):
        with open("keinginan.txt", "w") as file:
            for index in range(self.listWidget_keinginan.count()):
                file.write(self.listWidget_keinginan.item(index).text() + "\n")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())