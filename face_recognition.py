from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import mysql.connector
import cv2
import numpy as np
from time import strftime
from datetime import datetime


class Face_recognition:
    
    def __init__(self, root):
        self.root = root     
        self.root.geometry("1530x790+0+0")  
        self.root.title("Face Recognition Based Attendance System")

        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=1530, height=45 )

        # 1st image
        img_top = Image.open(r"college_images\face_detector1.jpg")
        img_top = img_top.resize((650, 700), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=650, height=700)

        # 2nd image
        img_bottom = Image.open(r"college_images\facial_recognition_system_identification_digital_id_security_scanning_thinkstock_858236252_3x3-100740902-large.jpg")
        img_bottom = img_bottom.resize((950, 700), Image.LANCZOS)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)

        f_lbl = Label(self.root, image=self.photoimg_bottom)
        f_lbl.place(x=650, y=55, width=950, height=700)

        # button
        b1_1 = Button(f_lbl, text="Face Recognition", command=self.face_recognition, cursor='hand2',  font=("times new roman", 18, "bold"),bg="darkgreen", fg="white")
        b1_1.place(x=375, y=620, width=200, height=40)

    
    #===== attendance ========
    def mark_attendance(self, i , r, n, d):
        i = str(i)
        with open("group33.csv", "r+", newline="\n") as f :
              myDataList = f.readlines()
              name_list = []
              for line in myDataList:
                  entry = line.split((","))   #Subhadeep,2,IT
                  name_list.append(entry[0])
            #   if((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
              if i not in name_list:
                  now = datetime.now()
                  d1 = now.strftime("%d/%m/%Y")
                  dtString = now.strftime("%H:%M:%S")
                  f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")


                  



    



    
    # === face recognition =====

    def face_recognition(self):
        def draw_boundry(img, classifier, scaleFactor, minNeighbours, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(
                gray_image,
                scaleFactor=1.1,
                minNeighbors=5
            )

            print("Faces detected:", len(features))

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x,y), (x+w, y+h), (0, 255, 0), 3)
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                print("Predicted ID:", id)
                print("Prediction Value:", predict)
                confidence = int((100*(1-predict/300)))

                conn = mysql.connector.connect(host="localhost", username="root", password="Subhadeep@123", database="face_recognition")
                my_cursor = conn.cursor()

                my_cursor.execute("select Name from student where `Student id` ="+str(id))
                n = my_cursor.fetchone()
                n = "+".join(n)

                my_cursor.execute("select Roll from student where `Student id` ="+str(id))
                r = my_cursor.fetchone()
                r = "+".join(r)

                my_cursor.execute("select Dep from student where `Student id` ="+str(id))
                d = my_cursor.fetchone()
                d = "+".join(d)

                # my_cursor.execute("select `Student id` from student where `Student id` ="+str(id))
                # i = my_cursor.fetchone()
                # i = "+".join(i)




                if confidence > 65:
                    cv2.putText(img, f"ID: {id}", (x, y-80),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)

                    cv2.putText(img, f"Roll: {r}", (x, y-55),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)

                    cv2.putText(img, f"Name: {n}", (x, y-30),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)

                    cv2.putText(img, f"Dep: {d}", (x, y-5),
                               cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                    self.mark_attendance(id, r, n, d)
                else:
                    cv2.rectangle(img, (x,y), (x+w, y+h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face",(x,y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    
                coord = [x, y, w, h]

            return coord
        
        def recognize(img, clf, faceCascade):
            coord = draw_boundry(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf)
            return img
        
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        print("Cascade Loaded:", not faceCascade.empty())
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        # while True:
        #     ret, img = video_cap.read()
        #     img = recognize(img, clf, faceCascade)
        #     cv2.imshow("Welcome To Face Recognition", img)

        #     if cv2.waitKey(1) == 13:
        #         break
        while True:
            ret, img = video_cap.read()

            if not ret:
               break

            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)

            key = cv2.waitKey(1) & 0xFF

            # Enter key
            if key == 13:
               break

            # Window closed using X button
            if cv2.getWindowProperty("Welcome To Face Recognition",
                             cv2.WND_PROP_VISIBLE) < 1:
                break

        video_cap.release()
        cv2.destroyAllWindows()





if __name__ == "__main__" : 
    root = Tk()
    obj = Face_recognition(root)
    root.mainloop()