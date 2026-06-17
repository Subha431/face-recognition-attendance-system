from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import mysql.connector
import cv2
import csv
from tkinter import filedialog

mydata = []
class Attendance:
    
    def __init__(self, root):
        self.root = root     
        self.root.geometry("1530x790+0+0")  
        self.root.title("Face Recognition Based Attendance System")

        # ==== text variables =======
        self.var_attend_id = StringVar()
        self.var_attend_roll = StringVar()
        self.var_attend_name = StringVar()
        self.var_attend_dep= StringVar()
        self.var_attend_time = StringVar()
        self.var_attend_date = StringVar()
        self.var_attend_attendance = StringVar()


        # first image
        img1 = Image.open(r"college_images\iStock-182059956_18390_t12.jpg")
        img1 = img1.resize((800, 200), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=0, y=0, width=800, height=200)

        # second image
        img2 = Image.open(r"college_images\har.jpg")
        img2 = img2.resize((800, 200), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=800, y=0, width=800, height=200)

        # bg image
        img4 = Image.open(r"college_images\bg.jpg")
        img4 = img4.resize((1530, 790 ), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        bg_img = Label(self.root, image=self.photoimg4)
        bg_img.place(x=0, y=200, width=1530, height=790)

        title_lbl = Label(bg_img, text="ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman", 35, "bold"), bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=1530, height=45 )

        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=10, y=55, width=1480, height=600)

        #left label frame
        Left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Attendance Details", font=("times new roman", 12, "bold"))
        Left_frame.place(x=10, y=10, width=730, height=550)

        img_left_path = os.path.join("college_images", "AdobeStock_303989091.jpeg")
        img_left = Image.open(img_left_path)
        img_left = img_left.resize((720, 130), Image.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        f_lbl = Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=5, y=0, width=720, height=130) 

        left_inside_frame = Frame(Left_frame, bd=2, relief=RIDGE, bg="white")
        left_inside_frame.place(x=0, y=135, width=720, height=370)

        # labels and entry
        # attendance id
        attendance_id_label = Label(left_inside_frame, text="Attendance ID: ", font=("times new roman", 13, "bold"), bg="white")
        attendance_id_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)
  
        studentID_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attend_id, font=("times new roman", 13, "bold"))
        studentID_entry.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        # Roll NO
        roll_no_label = Label(left_inside_frame, text="Roll No: ", font=("times new roman", 13, "bold"), bg="white")
        roll_no_label.grid(row=0, column=2, padx=4, pady=8)
  
        roll_no_entry = ttk.Entry(left_inside_frame,  width=20, textvariable=self.var_attend_roll, font=("times new roman", 13, "bold"))
        roll_no_entry.grid(row=0, column=3, pady=8)

        # date
        date_label = Label(left_inside_frame, text="Name: ", font=("times new roman", 13, "bold"), bg="white")
        date_label.grid(row=1, column=0)
  
        date_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attend_name, font=("times new roman", 13, "bold"))
        date_entry.grid(row=1, column=1, pady=8)

        # department
        department_label = Label(left_inside_frame, text="Department: ", font=("times new roman", 13, "bold"), bg="white")
        department_label.grid(row=1, column=2)
  
        department_entry = ttk.Entry(left_inside_frame,  width=20, textvariable=self.var_attend_dep, font=("times new roman", 13, "bold"))
        department_entry.grid(row=1, column=3, pady=8)

        # time
        time_label = Label(left_inside_frame, text="Time: ", font=("times new roman", 13, "bold"), bg="white")
        time_label.grid(row=2, column=0)
  
        time_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attend_time,font=("times new roman", 13, "bold"))
        time_entry.grid(row=2, column=1, pady=8)

        # date
        date_label = Label(left_inside_frame, text="Date: ", font=("times new roman", 13, "bold"), bg="white")
        date_label.grid(row=2, column=2)
  
        date_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attend_date, font=("times new roman", 13, "bold"))
        date_entry.grid(row=2, column=3, pady=8)

        # attendance
        attendance_label = Label(left_inside_frame,  text="Attendance Status: ", font=("times new roman", 13, "bold"), bg="white")
        attendance_label.grid(row=3, column=0)
  
        attendance_combo = ttk.Combobox(left_inside_frame, textvariable=self.var_attend_attendance,font=("times new roman", 13, "bold"), state="readonly", width=18)
        attendance_combo["values"] =("Status", "Present", "Absent")
        attendance_combo.current(0)
        attendance_combo.grid(row=3, column=1, pady=8)

        # buttons frame
        btn_frame = Frame(left_inside_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=0, y=300, width=715, height=35)

        save_btn = Button(btn_frame, text="Import CSV", command=self.importCSV, width=17, font=("times new roman", 13, "bold"), bg="blue", fg="white")
        save_btn.grid(row=0, column=0)

        update_btn = Button(btn_frame, text="Export CSV", command=self.exportCSV, width=17, font=("times new roman", 13, "bold"), bg="blue", fg="white")
        update_btn.grid(row=0, column=1)

        delete_btn = Button(btn_frame, text="Update",  width=17, font=("times new roman", 13, "bold"), bg="blue", fg="white")
        delete_btn.grid(row=0, column=2)

        reset_btn = Button(btn_frame, text="Reset", command=self.reset_data,  width=17, font=("times new roman", 13, "bold"), bg="blue", fg="white")
        reset_btn.grid(row=0, column=3)





        #right label frame
        Right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Details", font=("times new roman", 12, "bold"))
        Right_frame.place(x=750, y=10, width=715, height=550)

        table_frame = Frame(Right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=5, y=5, width=700, height=465)

        #scroll bar table
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.attendanceReportTable = ttk.Treeview(table_frame, column=("id", "roll", "name","department","time","date","attendance"),xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.attendanceReportTable.xview)
        scroll_y.config(command=self.attendanceReportTable.yview)

        self.attendanceReportTable.heading("id", text="Attendance ID")
        self.attendanceReportTable.heading("roll", text="Roll")
        self.attendanceReportTable.heading("name", text="Name")
        self.attendanceReportTable.heading("department", text="Department")
        self.attendanceReportTable.heading("time", text="Time")
        self.attendanceReportTable.heading("date", text="Date")
        self.attendanceReportTable.heading("attendance", text="Attendance")

        self.attendanceReportTable["show"] = "headings"
        self.attendanceReportTable.column("id", width=100)
        self.attendanceReportTable.column("roll", width=100)
        self.attendanceReportTable.column("name", width=100)
        self.attendanceReportTable.column("department", width=100)
        self.attendanceReportTable.column("time", width=100)
        self.attendanceReportTable.column("date", width=100)
        self.attendanceReportTable.column("attendance", width=100)

        self.attendanceReportTable.pack(fill=BOTH, expand=1)

        self.attendanceReportTable.bind("<ButtonRelease>", self.get_cursor)

        # fetch data ===============
    def fetchData(self, rows):
        self.attendanceReportTable.delete(*self.attendanceReportTable.get_children())
        for i in rows:
            self.attendanceReportTable.insert("", END, values=i)

    #import csv
    def importCSV(self):
        global mydata 
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"),("All File", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            # for i in csvread:
            #     mydata.append(i)
            for i in csvread:
                if any(field.strip() for field in i):
                    mydata.append(i)
            # print("Imported Data:", mydata)
            self.fetchData(mydata)

    # export csv
    def exportCSV(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data found to export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"),("All File", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                exp_write=csv.writer(myfile, delimiter="," )
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export", "Your data exported to "+ os.path.basename(fln) + " successfully")
                print("EXPORT FINISHED")
        
        except Exception as es:
                messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)
            

         
    def get_cursor(self, event=""):
        cursor_row = self.attendanceReportTable.focus()
        content = self.attendanceReportTable.item(cursor_row)
        rows = content["values"]
        self.var_attend_id.set(rows[0])
        self.var_attend_roll.set(rows[1])
        self.var_attend_name.set(rows[2])
        self.var_attend_dep.set(rows[3])
        self.var_attend_time.set(rows[4])
        self.var_attend_date.set(rows[5])
        self.var_attend_attendance.set(rows[6])

    def reset_data(self):
        self.var_attend_id.set("")
        self.var_attend_roll.set("")
        self.var_attend_name.set("")
        self.var_attend_dep.set("")
        self.var_attend_time.set("")
        self.var_attend_date.set("")
        self.var_attend_attendance.set("")
        







        




if __name__ == "__main__" : 
    root = Tk()
    obj = Attendance(root)
    root.mainloop()