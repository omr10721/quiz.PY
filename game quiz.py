#step 1: import modules -> pyqt5
from PyQt5.QtCore import * #install core2 penting di pyqt5
from PyQt5.QtWidgets import * #install btn, label, textinput, dll
from random import * #bikin nomor acak
 
#step 2: buat dulu app dan main window (1 halaman aja)
app = QApplication([])

window = QWidget() 
#mengatur ukuran layar -> rezise
window.resize(800,400) #lebar x tinggi
window.setWindowTitle("App quiz game")
window.setStyleSheet("background-color: brown")


#step 3: membuat pertanyaan dan jawaban pilihan ganda
lb_pertanyaan = QLabel(text='?')
lb_pertanyaan.setStyleSheet("color: white;font-size:30px;")
group_hal_pertanyaan = QGroupBox('pilihan jawaban:')
group_hal_pertanyaan.setStyleSheet("color: white;font-size:30px;")
button_jawaban1 = QRadioButton(text='A')
button_jawaban1.setStyleSheet("color: white;font-size:30px;")
button_jawaban2 = QRadioButton(text='B')
button_jawaban2.setStyleSheet("color: white;font-size:30px;")
button_jawaban3 = QRadioButton(text='C')
button_jawaban3.setStyleSheet("color: white;font-size:30px;")
button_jawaban4 = QRadioButton(text='D')
button_jawaban4.setStyleSheet("color: white;font-size:30px;")
shadow = QGraphicsDropShadowEffect()
shadow.setBlurRadius(15)
shadow.setXOffset(3)
shadow.setYOffset(3)
shadow.setColor(Qt.gray)
button = QPushButton("jawab")
button.setStyleSheet("color: white;font-size:30px;")
button.setGraphicsEffect(shadow)
radio_button = QButtonGroup()
radio_button.addButton(button_jawaban1)
radio_button.addButton(button_jawaban2)
radio_button.addButton(button_jawaban3)
radio_button.addButton(button_jawaban4)
group_hal_jawaban = QGroupBox("hasil")
group_hal_jawaban.setStyleSheet("color: white;font-size:30px;")
hasil = QLabel(".........")
hasil.setStyleSheet("color: white;font-size:30px;")
betul_salah = QLabel("jawaban kamu betul atau salah")
betul_salah.setStyleSheet("color: white;font-size:30px;")
scorebox = QGroupBox('Score')
scorebox.setStyleSheet("color: white;font-size:30px;")
score_label = QLabel()
score_label.setStyleSheet("color: white;font-size:30px;")
score_layout = QVBoxLayout()
score_layout.addWidget(score_label)
scorebox.setLayout(score_layout)
scorebox.hide()
#step 4: buat fungsi dan class untuk mengetahui jawaban yang dipilih benar atau salah
class question():
    def __init__(self,pertanyaan,jawaban_benar,jawaban_salah1,jawaban_salah2,jawaban_salah3):
        self.pertanyaan = pertanyaan
        self.jawaban_benar = jawaban_benar
        self.jawaban_salah1 = jawaban_salah1
        self.jawaban_salah2 = jawaban_salah2
        self.jawaban_salah3 = jawaban_salah3
    #fungsi untuk tampilin result
def show_result():
    group_hal_pertanyaan.hide()
    group_hal_jawaban.show()
    button.setText('pertanyaan selanjutnya')

#fungsi untuk tampilin hal pertanyaan
def show_quest():
    group_hal_pertanyaan.show()
    group_hal_jawaban.hide()
    button.setText('jawab')
    #direset dulu
    radio_button.setExclusive(False)
    button_jawaban1.setChecked(False)
    button_jawaban2.setChecked(False)
    button_jawaban3.setChecked(False)
    button_jawaban4.setChecked(False)
    #baru radio button bisa nerima jawaban
    radio_button.setExclusive(True)
list_jawaban = [button_jawaban1,button_jawaban2,button_jawaban3,button_jawaban4]
def next_quest(q: question):
    shuffle(list_jawaban)
    list_jawaban[0].setText(q.jawaban_benar)
    list_jawaban[1].setText(q.jawaban_salah1)
    list_jawaban[2].setText(q.jawaban_salah2)
    list_jawaban[3].setText(q.jawaban_salah3)
    lb_pertanyaan.setText(q.pertanyaan)
    betul_salah.setText(q.jawaban_benar)
    show_quest()
def show_correct_ans(list_ans):
    hasil.setText(list_ans)
    show_result()
def check_list_ans():
    if list_jawaban[0].isChecked():
        show_correct_ans('benar sekalii')
        window.score += 1
    else:
        if list_jawaban[1].isChecked() or list_jawaban[2].isChecked() or list_jawaban[3].isChecked():
            show_correct_ans('belajar lagi')
def show_final_score():
    group_hal_pertanyaan.hide()
    group_hal_jawaban.hide()
    scorebox.show()
    button.hide()
    lb_pertanyaan.setText("")
    
    rating = (window.score/window.questnow)*100
    score_text = f"STATISTIC\nTotal Question: {window.questnow}\nRight answer: {window.score}\nRating: {rating:.1f}%"

    score_label.setText(score_text)
def change_quest():
    if len(q) > 0:
        if len(q) == 1: 
            window.questnow += 1
            current_quest = randint(0, len(q)-1)
            quest = q[current_quest] #menentukan quest
            next_quest(quest) #tampilin quest
            q.remove(quest)
            button.setText('Submit')
        else:
            window.questnow += 1
            current_quest = randint(0, len(q)-1)
            quest = q[current_quest] #menentukan quest
            next_quest(quest) #tampilin quest
            q.remove(quest)
    else:
        show_final_score()
def click_ok(): #
    if button.text() == 'jawab':
        check_list_ans()
    else:
        change_quest()

#step 5: membuat layoutnya
layout = QVBoxLayout()
layout2 = QHBoxLayout()
layout3 = QHBoxLayout()  
layout2.addWidget(button_jawaban1, alignment=Qt.AlignLeft) 
layout2.addWidget(button_jawaban2, alignment=Qt.AlignLeft)
layout3.addWidget(button_jawaban3, alignment=Qt.AlignLeft)
layout3.addWidget(button_jawaban4, alignment=Qt.AlignLeft)
layout.addLayout(layout2)
layout.addLayout(layout3)
group_hal_pertanyaan.setLayout(layout)
layout_halaman_jawaban = QVBoxLayout()
layout_halaman_jawaban.addWidget(hasil,alignment=(Qt.AlignLeft|Qt.AlignTop))
layout_halaman_jawaban.addWidget(betul_salah,alignment=Qt.AlignHCenter)
group_hal_jawaban.setLayout(layout_halaman_jawaban)
#layout untuk desain kseluruhan
layout_h_1 = QHBoxLayout()
layout_h_2 = QHBoxLayout()
layout_h_3 = QHBoxLayout()

#kenapa 3 kali? karena horizontalnya ada 3
#layout h 1 paling atas (QUESTION)
layout_h_1.addWidget(lb_pertanyaan)
#tengah
layout_h_2.addWidget(group_hal_pertanyaan)
layout_h_2.addWidget(group_hal_jawaban)
layout_h_2.addWidget(scorebox)
group_hal_jawaban.hide()
#bawah
layout_h_3.addStretch(1)
layout_h_3.addWidget(button, stretch=2)
layout_h_3.addStretch(1)

#layout ini buat pas ditengah tengah window
layout_center = QVBoxLayout()
layout_center.addLayout(layout_h_1, stretch=1)
layout_center.addLayout(layout_h_2, stretch=8)
layout_center.addStretch(1)
layout_center.addLayout(layout_h_3, stretch=5)
layout_center.addStretch(5)

#untuk baut spasi dari masing masing konten
layout_center.setSpacing(3)

#step 6: setting main window punya layout
window.setLayout(layout_center)

#step 7: buat koneksi button
button.clicked.connect(click_ok)

#step 8: buat pertanyaannya
window.score = 0
window.questnow = 0
q = list()
q.append(question("3x3?","9",'3',"4","5"))
q.append(question("siapa pemilik google?","Larry Page dan Sergey Brin","David Bazucki","moonton","Markus Notch Persson"))
q.append(question("siapa pemilik minecraft?","Markus Notch Persson","larry page dan sergey brin","david bazucki","montoon"))
q.append(question("siapa pemilik roblox?","david bazucki","larry page dan sergey brin","Markus Notch Persson","moonton"))
q.append(question("siapa pemilik mobile legend?","moonton","david bazucki","larry page dan sergey brin","Markus Notch Persson"))
q.append(question("siapa yang menemukan lampu?","Thomas alva edison","albert enstein","isaac newtoon","alexander grahambell"))
q.append(question("siapa yang menemukan gravitasi?","isaac newton","alexander grahambell","albert enstein","Thomas alva edison"))
q.append(question("siapa orang terpintar di dunia?","albert enstein","alexander grahambell","isaac newton","Thomas alva edison"))
q.append(question("siapa orang yang pertama kali menemukan telepon di dunia?","alexander grahambell","isaac newton","albert enstein","Thomas alva edison"))
q.append(question("siapa orang terkaya di dunia?","elon mask","albert enstein","alexander grahambell","isaac newton"))
change_quest()
window.show()
app.exec()