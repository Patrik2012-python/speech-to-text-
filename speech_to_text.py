from tkinter import *
#operating system
import os
#wavio
import wavio
#sound device
import sounddevice as sd
#speech recognition
import speech_recognition as sr
#message box
from tkinter import messagebox
#file dialog
from tkinter.filedialog import asksaveasfile
#this will create output window
window = Tk()
#a title for the window
window.title('text to speech')
#window size
window.geometry('600x700')
#bg color
window.configure(bg='white')
#samplerate= soundwaves per second
def record_audio(filename='billyJean.wav',duration=10,sample_rate=44100):
    print('record the audio now')
    #depending on the duration of the file, you multiply samplerate with every second
    audio=sd.rec(int(duration * sample_rate), samplerate= sample_rate, channels = 1, dtype= "int16")
    sd.wait()
    print('record is complete now')
    #write the record wavio onto the file
    wavio.write(filename,audio,sample_rate,sampwidth=2)

def transalate():
    audiofile='temporary_audio.wav'
    #calling function
    record_audio(audiofile)
    #used to recognize speech
    recognizer=sr.Recognizer()
    #opening audiofile
    with sr.AudioFile(audiofile) as source:
        print('processing audio...')
        #recognizer will be applied onto the recorded file
        audio_data=recognizer.record(source)
        #converting into the text
        text=recognizer.recognize_google(audio_data)
        #whatever the existing text is in the box will be deleted
        big_text.delete(1.0,END)
        #whatever the transalated text is there, it will be added to the text box
        big_text.insert(END,text)

def save_file():
    output_file= asksaveasfile(defaultextension='.txt')
    if output_file:
        output_file.write(big_text.get('1.0',END))
        output_file.close()







stt_heading = Label(window,bg='orange',text='Speech To Text',font=('Ariel',30,'bold'))
stt_heading.place(x=150,y=50)


record_button= Button(window,text='Click me to start recording!',bg='red',font=('Ariel',20,'bold'),command=transalate)
record_button.place(x=100,y=250)

save_button= Button(window,text='Save As Text',bg='yellow',font=('Ariel',20,'bold'),command=save_file)
save_button.place(x=100,y=350)


big_text= Text(window,width=45,bg='light blue',height=10,font=('Ariel',15,'bold'))
big_text.place(x=50,y=450)

window.mainloop()