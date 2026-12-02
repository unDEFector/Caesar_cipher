import sys
import ctypes

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTextEdit, QSpinBox,
    QFrame, QTabWidget, QMessageBox,
    QComboBox, QLineEdit, QToolButton
)

from PyQt6.QtCore import Qt
from PyQt6.QtGui import (
    QFont, QIcon, QPixmap, QPainter,
    QColor, QPen
)


# ==================================================
# BACKEND
# ==================================================

ALPHABETS = {
    "Английский": string.ascii_lowercase,
    "Русский": "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
    "ASCII": string.ascii_letters + string.digits + string.punctuation
}


def caesar_cipher(text, shift, alphabet, decrypt=False):
    """
    Универсальный алгоритм шифра Цезаря.

    text - исходный текст
    shift- величина сдвига
    alphabet - используемый алфавит
    decrypt - режим дешифрования
    """

    if not alphabet or len(alphabet) < 2:
        raise ValueError("Алфавит должен содержать минимум 2 символа.")

    if len(set(alphabet)) != len(alphabet):
        raise ValueError("Алфавит не должен содержать повторяющиеся символы.")

    if decrypt:
        shift = -shift

    result = []

    for char in text:

        # Если символ непосредственно присутствует в алфавите
        if char in alphabet:
            index = alphabet.index(char)
            new_index = (index + shift) % len(alphabet)
            result.append(alphabet[new_index])

        # Поддержка верхнего регистра для алфавитов в нижнем регистре
        elif char.lower() in alphabet:
            index = alphabet.index(char.lower())
            new_index = (index + shift) % len(alphabet)

            new_char = alphabet[new_index]

            if char.isupper():
                new_char = new_char.upper()

            result.append(new_char)

        # Символы, которых нет в алфавите, остаются без изменений
        else:
            result.append(char)

    return "".join(result)


def encrypt(text, shift, alphabet):
    return caesar_cipher(text, shift, alphabet)


def decrypt(text, shift, alphabet):
    return caesar_cipher(text, shift, alphabet, decrypt=True)


# ==================================================
# APPLICATION ICON
# ==================================================
def create_app_icon():
    pixmap = QPixmap(128, 128)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    # Фон иконки
    painter.setBrush(QColor("#B98261"))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.drawRoundedRect(5, 5, 118, 118, 30, 30)

    # Декоративная буква C
    pen = QPen(QColor("#FAF7F1"), 11)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    painter.setPen(pen)
    painter.setBrush(Qt.BrushStyle.NoBrush)

    painter.drawArc(30, 30, 68, 68, 45 * 16, 270 * 16)

    # Центральная точка
    painter.setBrush(QColor("#FAF7F1"))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.drawEllipse(78, 53, 12, 12)

    painter.end()

    return QIcon(pixmap)


# ==================================================
# QSS — BEIGE THEME
# ==================================================
STYLE = """
QMainWindow {
    background-color: #EDE3D3;
}

QWidget {
    color: #493B30;
    font-family: 'Segoe UI';
    font-size: 14px;
}

QLabel#title {
    font-size: 29px;
    font-weight: bold;
    color: #493B30;
}

QLabel#subtitle {
    font-size: 12px;
    color: #998776;
}

QLabel#section_title {
    font-size: 20px;
    font-weight: bold;
    color: #493B30;
}

QLabel#field_label {
    color: #8C7967;
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#counter {
    color: #A99A8B;
    font-size: 11px;
}

QFrame#card {
    background-color: #FAF7F1;
    border: 1px solid #E1D5C5;
    border-radius: 15px;
}

QTextEdit {
    background-color: #F5F0E8;
    border: 1px solid #E6DCCE;
    border-radius: 9px;
    padding: 12px;
    color: #493B30;
    selection-background-color: #B98261;
    font-size: 14px;
}

QTextEdit:focus {
    border: 1px solid #B98261;
}


/* Поле ключа */
QSpinBox {
    background-color: #FAF7F1;
    border: 1px solid #DCCDBB;
    border-radius: 12px;
    padding: 6px 10px;
    color: #493B30;
    min-height: 24px;
}

QSpinBox::up-button,
QSpinBox::down-button {
    background-color: #EDE3D3;
    border: none;
    border-radius: 10px;
    width: 27px;
    margin: 3px;
}

QSpinBox::up-button:hover,
QSpinBox::down-button:hover {
    background-color: #DCC8B3;
}

QSpinBox::up-button:pressed,
QSpinBox::down-button:pressed {
    background-color: #C9AE94;
}

QSpinBox::up-arrow {
    image: url(icons/arrow-up.svg);
    width: 12px;
    height: 12px;
}

QSpinBox::down-arrow {
    image: url(icons/arrow-down.svg);
    width: 12px;
    height: 12px;
}

/* Выпадающий список */
QComboBox {
    background-color: #FAF7F1;
    border: 1px solid #DCCDBB;
    border-radius: 12px;
    padding: 8px 12px;
    color: #493B30;
    min-height: 24px;
}

QComboBox:hover {
    border: 1px solid #B98261;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: center right;
    width: 32px;
    border: none;
    border-radius: 10px;
    margin-right: 3px;
}

QComboBox::down-arrow {
    image: none;
    width: 0;
    height: 0;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #725B48;
}

/* Выпадающее меню */
QComboBox QAbstractItemView {
    background-color: #FAF7F1;
    color: #493B30;
    selection-background-color: #E9D7C5;
    selection-color: #493B30;
    border: 1px solid #DCCDBB;
    border-radius: 12px;
    padding: 5px;
    outline: none;
}

QComboBox QAbstractItemView::item {
    min-height: 30px;
    padding: 5px 10px;
    border-radius: 7px;
}

QComboBox QAbstractItemView::item:hover {
    background-color: #EEE3D5;
}

QPushButton {
    background-color: #B98261;
    border: none;
    border-radius: 9px;
    padding: 12px 18px;
    color: #FFFFFF;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #A86F4E;
}

QPushButton:pressed {
    background-color: #925D40;
}

QPushButton#clear {
    background-color: transparent;
    border: 1px solid #D5C5B3;
    color: #816E5C;
}

QPushButton#clear:hover {
    background-color: #EEE5D9;
}

QToolButton#copy {
    background-color: transparent;
    border: 1px solid #E1D5C5;
    border-radius: 7px;
    color: #98765D;
    font-size: 19px;
    padding: 3px;
}

QToolButton#copy:hover {
    background-color: #EEE3D5;
    color: #9D6244;
}

QTabWidget::pane {
    border: none;
    margin-top: 15px;
}

QTabBar::tab {
    background-color: #E4D9C9;
    color: #887664;
    padding: 12px 25px;
    margin-right: 8px;
    border-radius: 8px;
    font-weight: bold;
}

QTabBar::tab:selected {
    background-color: #B98261;
    color: white;
}

QTabBar::tab:hover:!selected {
    background-color: #DCD0BF;
}

QScrollBar:vertical {
    background: #F5F0E8;
    width: 7px;
    margin: 3px;
}

QScrollBar::handle:vertical {
    background: #CDBBA7;
    border-radius: 3px;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

QStatusBar {
    background-color: #E4D9C9;
    color: #887664;
    border-top: 1px solid #D8C8B4;
    font-size: 11px;
}

QStatusBar::item {
    border: none;
}
"""


# ==================================================
# CIPHER TAB
# ==================================================
class CipherTab(QWidget):

    def __init__(self, mode, main_window):
        super().__init__()

        self.mode = mode
        self.main_window = main_window

        self.setup_ui()

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(17)
        main_layout.setContentsMargins(10, 15, 10, 10)

        # Заголовок
        title = QLabel(
            "Шифрование текста"
            if self.mode == "encrypt"
            else "Дешифрование текста"
        )
        title.setObjectName("section_title")

        description = QLabel(
            "Преобразуйте обычный текст в зашифрованный"
            if self.mode == "encrypt"
            else "Восстановите исходное сообщение"
        )
        description.setObjectName("subtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(description)

        # Настройки алгоритма
        settings_layout = QHBoxLayout()
        settings_layout.setSpacing(12)

        # Выбор алфавита
        alphabet_layout = QVBoxLayout()

        alphabet_label = QLabel("НАБОР СИМВОЛОВ")
        alphabet_label.setObjectName("field_label")

        self.alphabet_combo = QComboBox()
        self.alphabet_combo.addItems([
            "Английский",
            "Русский",
            "ASCII",
            "Свой алфавит"
        ])

        self.alphabet_combo.currentTextChanged.connect(
            self.toggle_custom_alphabet
        )

        alphabet_layout.addWidget(alphabet_label)
        alphabet_layout.addWidget(self.alphabet_combo)

        # Ключ
        key_layout = QVBoxLayout()

        key_label = QLabel("КЛЮЧ (СДВИГ)")
        key_label.setObjectName("field_label")

        self.key_input = QSpinBox()
        self.key_input.setRange(0, 1000000)
        self.key_input.setValue(3)

        key_layout.addWidget(key_label)
        key_layout.addWidget(self.key_input)

        settings_layout.addLayout(alphabet_layout, 2)
        settings_layout.addLayout(key_layout, 1)

        main_layout.addLayout(settings_layout)

        # Пользовательский алфавит
        self.custom_alphabet = QLineEdit()
        self.custom_alphabet.setPlaceholderText(
            "Например: ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        )
        self.custom_alphabet.hide()

        main_layout.addWidget(self.custom_alphabet)

        # Исходный текст
        input_card = QFrame()
        input_card.setObjectName("card")

        input_layout = QVBoxLayout(input_card)
        input_layout.setContentsMargins(15, 15, 15, 15)
        input_layout.setSpacing(10)

        input_header = QHBoxLayout()

        input_label = QLabel("ИСХОДНЫЙ ТЕКСТ")
        input_label.setObjectName("field_label")

        self.input_count = QLabel("0 символов")
        self.input_count.setObjectName("counter")

        input_header.addWidget(input_label)
        input_header.addStretch()
        input_header.addWidget(self.input_count)

        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText(
            "Введите текст для обработки..."
        )
        self.input_text.setMinimumHeight(135)

        self.input_text.textChanged.connect(
            self.update_input_count
        )

        input_layout.addLayout(input_header)
        input_layout.addWidget(self.input_text)

        main_layout.addWidget(input_card)

        # Результат
        output_card = QFrame()
        output_card.setObjectName("card")

        output_layout = QVBoxLayout(output_card)
        output_layout.setContentsMargins(15, 15, 15, 15)
        output_layout.setSpacing(10)

        output_header = QHBoxLayout()

        output_label = QLabel("РЕЗУЛЬТАТ")
        output_label.setObjectName("field_label")

        output_header.addWidget(output_label)
        output_header.addStretch()

        self.output_count = QLabel("0 символов")
        self.output_count.setObjectName("counter")

        output_header.addWidget(self.output_count)

        # Иконка копирования внутри карточки результата
        self.copy_button = QToolButton()
        self.copy_button.setObjectName("copy")
        self.copy_button.setText("⧉")
        self.copy_button.setToolTip("Копировать результат")
        self.copy_button.setFixedSize(32, 30)

        self.copy_button.clicked.connect(self.copy_result)

        output_header.addWidget(self.copy_button)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setPlaceholderText(
            "Результат появится здесь..."
        )
        self.output_text.setMinimumHeight(135)

        output_layout.addLayout(output_header)
        output_layout.addWidget(self.output_text)

        main_layout.addWidget(output_card)

        # Основные кнопки
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)

        self.action_button = QPushButton(
            "✦  Зашифровать"
            if self.mode == "encrypt"
            else "✦  Дешифровать"
        )

        self.action_button.setMinimumHeight(45)
        self.action_button.clicked.connect(self.process_text)

        clear_button = QPushButton("Очистить")
        clear_button.setObjectName("clear")
        clear_button.setMinimumHeight(45)
        clear_button.clicked.connect(self.clear_fields)

        buttons_layout.addWidget(self.action_button, 2)
        buttons_layout.addWidget(clear_button, 1)

        main_layout.addLayout(buttons_layout)

        main_layout.addStretch()

    # Выбор пользовательского алфавита
    def toggle_custom_alphabet(self, value):

        is_custom = value == "Свой алфавит"

        self.custom_alphabet.setVisible(is_custom)

    # Получение выбранного алфавита
    def get_alphabet(self):

        selected = self.alphabet_combo.currentText()

        if selected == "Свой алфавит":
            alphabet = self.custom_alphabet.text()
        else:
            alphabet = ALPHABETS[selected]

        if len(alphabet) < 2:
            raise ValueError(
                "Алфавит должен содержать минимум 2 символа."
            )

        if len(set(alphabet)) != len(alphabet):
            raise ValueError(
                "В алфавите обнаружены повторяющиеся символы."
            )

        return alphabet

    # Шифрование / дешифрование
    def process_text(self):

        text = self.input_text.toPlainText()
        shift = self.key_input.value()

        if not text:
            self.main_window.statusBar().showMessage(
                "Введите текст для обработки.", 3000
            )
            return

        try:
            alphabet = self.get_alphabet()

            if self.mode == "encrypt":
                result = encrypt(text, shift, alphabet)
            else:
                result = decrypt(text, shift, alphabet)

            self.output_text.setPlainText(result)

            self.output_count.setText(
                f"{len(result)} символов"
            )

            self.main_window.statusBar().showMessage(
                "Текст успешно обработан.", 3000
            )

        except ValueError as error:

            QMessageBox.warning(
                self,
                "Ошибка настроек",
                str(error)
            )

    # Копирование
    def copy_result(self):

        text = self.output_text.toPlainText()

        if not text:
            self.main_window.statusBar().showMessage(
                "Нет результата для копирования.", 3000
            )
            return

        QApplication.clipboard().setText(text)

        self.main_window.statusBar().showMessage(
            "✓  Результат скопирован в буфер обмена.", 3000
        )

    # Очистка
    def clear_fields(self):

        self.input_text.clear()
        self.output_text.clear()

        self.input_count.setText("0 символов")
        self.output_count.setText("0 символов")

        self.main_window.statusBar().showMessage(
            "Поля очищены.", 2000
        )

    # Счётчик символов
    def update_input_count(self):

        count = len(self.input_text.toPlainText())

        self.input_count.setText(
            f"{count} символов"
        )


# ==================================================
# MAIN WINDOW
# ==================================================

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Шифр Цезаря (Caesar Cipher)")
        self.setMinimumSize(780, 720)
        self.resize(900, 790)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 25, 30, 15)
        main_layout.setSpacing(15)

        # Шапка
        header = QHBoxLayout()

        logo = QLabel("◈")
        logo.setStyleSheet("""
            color: #B98261;
            font-size: 37px;
            font-weight: bold;
        """)

        title_layout = QVBoxLayout()
        title_layout.setSpacing(2)

        title = QLabel("Caesar Cipher")
        title.setObjectName("title")

        subtitle = QLabel(
            "Инструмент классического шифрования текста"
        )
        subtitle.setObjectName("subtitle")

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)

        header.addWidget(logo)
        header.addLayout(title_layout)
        header.addStretch()

        version = QLabel("DESKTOP EDITION")
        version.setStyleSheet("""
            color: #A18D79;
            font-size: 10px;
            font-weight: bold;
        """)

        header.addWidget(version)

        main_layout.addLayout(header)

        # Разделитель
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setStyleSheet(
            "background-color: #D8C8B4; max-height: 1px;"
        )

        main_layout.addWidget(line)

        # Вкладки
        self.tabs = QTabWidget()

        self.encrypt_tab = CipherTab("encrypt", self)
        self.decrypt_tab = CipherTab("decrypt", self)

        self.tabs.addTab(
            self.encrypt_tab,
            "  ✦  Шифрование  "
        )

        self.tabs.addTab(
            self.decrypt_tab,
            "  ◈  Дешифрование  "
        )

        main_layout.addWidget(self.tabs)

        # Нижняя подпись
        footer = QLabel(
            "CAESAR CIPHER  |  Классический алгоритм шифрования"
        )

        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        footer.setStyleSheet("""
            color: #A18D79;
            font-size: 10px;
            padding: 8px;
        """)

        main_layout.addWidget(footer)

        # Строка состояния
        self.statusBar().showMessage(
            "Готово к работе"
        )


# ==================================================
# APPLICATION ENTRY POINT
# ==================================================

if __name__ == "__main__":

    # Идентификатор приложения Windows
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "CaesarCipher.Desktop.Application"
        )

    app = QApplication(sys.argv)

    app.setStyle("Fusion")
    app.setStyleSheet(STYLE)

    # Иконка приложения
    app_icon = create_app_icon()

    app.setWindowIcon(app_icon)

    window = MainWindow()
    window.setWindowIcon(app_icon)
    window.show()

    sys.exit(app.exec())
