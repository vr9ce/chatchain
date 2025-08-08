import json
from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QPlainTextEdit, QSplitter, QTextEdit, QWidget, QHBoxLayout, \
    QPushButton, QSizePolicy, QVBoxLayout, QLabel, QLineEdit

from Thread import Thread


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

        self.thread = Thread(self)
        self.thread.start()

        self.thread.sigMsg.connect(self.onMsg)
        self.thread.sigSendSuccess.connect(self.onSendSuccess)


    def initUI(self):
        self.textEdit = QTextEdit()
        self.textEdit.setReadOnly(True)

        widget = QWidget()
        widget.setMaximumHeight(200)
        widget.setLayout(QVBoxLayout())

        hLayout = QHBoxLayout()
        self.nameLineEdit = QLineEdit()
        hLayout.addWidget(QLabel("名称："))
        hLayout.addWidget(self.nameLineEdit)
        widget.layout().addLayout(hLayout)

        hLayout2 = QHBoxLayout()
        widget.layout().addLayout(hLayout2)
        self.textEdit2 = QTextEdit()
        self.sendBtn = QPushButton('发送')
        self.sendBtn.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        hLayout2.addWidget(self.textEdit2)
        hLayout2.addWidget(self.sendBtn)

        splitter = QSplitter(Qt.Vertical)
        splitter.addWidget(self.textEdit)
        splitter.addWidget(widget)
        self.setCentralWidget(splitter)

        self.sendBtn.clicked.connect(self.onSend)

    def closeEvent(self, event, /):
        self.thread.running = False
        self.thread.wait()

    def onMsg(self, msg):
        try:
            js = json.loads(msg)
            self.textEdit.append(f'<p><b style="color: #3574F0;">{js.get("name", "Unknown")}</b> <span style="color: #7A7E85;">{js.get("time", "Unknown")}</span></p>')
            self.textEdit.append("")
            self.textEdit.append(f'{js.get("msg", "Unknown")}')
            self.textEdit.append("")
        except:
            self.textEdit.append("")
            self.textEdit.append(f"{msg}")
            self.textEdit.append("")

    def onSendSuccess(self):
        self.sendBtn.setDisabled(False)

    def onSend(self):
        self.sendBtn.setDisabled(True)
        self.thread.msg = json.dumps({"name":self.nameLineEdit.text(), "time":datetime.now().strftime("%Y年%m月%d日 %H:%M:%S"), "msg":self.textEdit2.toPlainText()})
        self.textEdit2.clear()
