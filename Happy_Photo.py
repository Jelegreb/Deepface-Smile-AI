import cv2
from deepface import DeepFace
import time
import threading
import tkinter as tk # Librăria adăugată pentru a citi dimensiunea ecranului

print("Se inițializează modelul de AI... Acest lucru poate dura câteva secunde la prima rulare.")
coordonate_fata = None
analiza_in_curs = False 

def analizeaza_emotie():
    global ultima_emotie, frame, coordonate_fata, analiza_in_curs
    cadru_copie = frame.copy() 

    try:
        rezultate = DeepFace.analyze(cadru_copie, actions=['emotion'], enforce_detection=False, detector_backend='mtcnn')
        emotie_engleza = rezultate[0]['dominant_emotion']
        ultima_emotie = traduceri_emotii.get(emotie_engleza, emotie_engleza)
        coordonate_fata = rezultate[0]['region']        
        print(f"Emoție detectată: {ultima_emotie}")        
    except Exception as e:
        print(e)
    finally:
        analiza_in_curs = False 

try:
    import numpy as np
    dummy_img = np.zeros((100, 100, 3), dtype=np.uint8)
    DeepFace.analyze(dummy_img, actions=['emotion'], enforce_detection=False)
    print("Modelul a fost încărcat cu succes!")
except Exception as e:
    print(f"Eroare la inițializarea modelului: {e}")

cap = cv2.VideoCapture(0)
cadru_curent = 0
timp_ultima_poza = 0
ultima_emotie = "Așteptare..."

varsta = "Necunoscut"
gen_dominant = "Necunoscut"
etnie_dominanta = "Necunoscut"

traduceri_emotii = {
    'angry': 'Furie',
    'disgust': 'Dezgust',
    'fear': 'Frica',
    'happy': 'Fericire',
    'sad': 'Tristețe',
    'surprise': 'Surpriză',
    'neutral': 'Neutru'
}

print("\nCamera a pornit. Apasă tasta 'q' pentru a închide.")

lista_varste = []

# --- PARTEA NOUĂ: CENTRAREA FERESTREI ---

# 1. Aflăm dimensiunile monitorului tău
root = tk.Tk()
latime_ecran = root.winfo_screenwidth()
inaltime_ecran = root.winfo_screenheight()
root.destroy() # Închidem "cititorul" ascuns

# 2. Definim dimensiunea pe care o vrem pentru fereastra camerei
latime_fereastra = 800
inaltime_fereastra = 600

# 3. Aplicăm logica matematică discutată pentru axa X (stânga-dreapta) și Y (sus-jos)
x = (latime_ecran - latime_fereastra) // 2
y = (inaltime_ecran - inaltime_fereastra) // 2

# 4. Creăm fereastra, îi dăm dimensiunea și o mutăm pe centru
cv2.namedWindow("Detectare Emotii - Proiectul Nostru", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Detectare Emotii - Proiectul Nostru", latime_fereastra, inaltime_fereastra)
cv2.moveWindow("Detectare Emotii - Proiectul Nostru", x, y)
# ----------------------------------------

while True:
    ret, frame = cap.read()
    if not ret:
        break
        
    cadru_curent += 1

    if cadru_curent % 30 == 0 and not analiza_in_curs:
        analiza_in_curs = True
        threading.Thread(target=analizeaza_emotie).start()

    cv2.putText(frame, f"Emotie: {ultima_emotie}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2, cv2.LINE_AA)

    if coordonate_fata is not None:
        x_fata = coordonate_fata['x']
        y_fata = coordonate_fata['y']
        w_fata = coordonate_fata['w']
        h_fata = coordonate_fata['h']
        cv2.rectangle(frame, (x_fata, y_fata), (x_fata + w_fata, y_fata + h_fata), (0, 255, 0), 2)

    timp_curent = time.time()

    if ultima_emotie == 'Fericire' and (timp_curent - timp_ultima_poza) > 5:
        print("Am detectat zâmbetul! Aflăm datele complexe pentru raport...")
        
        lista_varste.clear() 
        
        for i in range(10):
            ret, frame_nou = cap.read()
            try:
                rezultate_raport = DeepFace.analyze(frame_nou, actions=['age', 'gender', 'race'], enforce_detection=False, detector_backend='mtcnn')
                varsta_curenta = rezultate_raport[0]['age']
                gen_dominant = rezultate_raport[0]['dominant_gender']
                etnie_dominanta = rezultate_raport[0]['dominant_race']
                
                lista_varste.append(varsta_curenta)
                print(f"Calcul vârstă pasul {i+1}: {varsta_curenta} ani")
            except Exception as e:
                print(f"Eroare la analiza raportului: {e}")

        if len(lista_varste) > 0:
            varsta_medie = sum(lista_varste) // len(lista_varste)
        else:
            varsta_medie = "Eroare la calcul"

        nume_poza = f"zambet_{int(timp_curent)}.jpg"
        cv2.imwrite(nume_poza, frame)
        print(f"Am salvat o poză cu zâmbetul tău: {nume_poza}")
        
        nume_txt = f"zambet_{int(timp_curent)}.txt"
        with open(nume_txt, 'w', encoding='utf-8') as f:
            f.write("--- RAPORT ANALIZA FACIALA ---\n")
            f.write(f"Emoție detectată: {ultima_emotie}\n")
            f.write(f"Vârsta estimată (medie): {varsta_medie}\n")
            f.write(f"Gen dominant: {gen_dominant}\n")
            f.write(f"Etnie dominantă: {etnie_dominanta}\n")
            
        print(f"Am salvat raportul analizei faciale: {nume_txt}")
        break    

    cv2.imshow("Detectare Emotii - Proiectul Nostru", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()