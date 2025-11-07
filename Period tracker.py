from customtkinter import *
from tkinter import messagebox
from tkcalendar import Calendar
import matplotlib.pyplot as plt
import mysql.connector
from datetime import datetime, timedelta
from db_config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

try:
    db = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
)
    cursor = db.cursor()
except mysql.connector.Error as err:
    messagebox.showerror("Database Error", f"Could not connect to database:\n{err}")
    db = None
    cursor = None





app = CTk()
app.geometry("600x500")
set_appearance_mode("Dark")
app.title("Stream Period Tracker")



def select_date():
    def submit_date():
        
        global selected_date_var
        global data
        
        selected_date = cal.selection_get()
        selected_date_var=selected_date.strftime("%Y-%m-%d")

        if selected_date_var :
        
            date_form.destroy()
      
    date_form = CTkToplevel(app)
    date_form.title("Select Date") 
    date_form.transient(app)

    cal = Calendar(date_form, selectmode='day', year=2025, month=3, day=28)
    cal.pack(fill="both", expand=True)

    submit_button = CTkButton(date_form, text="Submit", command=submit_date)
    submit_button.pack(pady=10)


def open_bleeding_form():
    def submit_bleeding():
        global selected_date_var
        heavy = heavy_bleeding.get()
        light = light_bleeding.get()
        spot = spotting.get()
        
        total_options=sum([heavy=="on",light=="on",spot=="on"])
        
        if total_options > 1 :
            messagebox.showerror("Error","Choose one option")
        
        elif heavy =="on" :
            bleeding_var='heavy'
           
        elif light=="on":
            bleeding_var='Light'
            
        elif spot=="on":
            bleeding_var="Spotting"
        
        query_check = "SELECT * FROM period WHERE Period_date=%s"
        cursor.execute(query_check, (selected_date_var,))
        result=cursor.fetchall()
        
        if result:
        # Date exists, update the record
           query_update = "UPDATE period SET Bleeding_type = %s WHERE Period_date = %s"
           cursor.execute(query_update, (bleeding_var, selected_date_var))
        else:
        # Date does not exist, insert a new record
           query_insert = "INSERT INTO period (Period_date, Bleeding_type) VALUES (%s, %s)"
           cursor.execute(query_insert, (selected_date_var, bleeding_var))
    
        db.commit()
    
        messagebox.showinfo("Submitted", "Your Info has been submitted")
        bleeding_form.destroy()

        print("Data updated successfully" if result else "Data added successfully")
        print("data added successfully")

    bleeding_form = CTkToplevel(app)
    bleeding_form.transient(app)
    bleeding_form.title("Bleeding form")
    
    bleeding_var = StringVar(value="off")
 


    checkbox_frame = CTkFrame(bleeding_form)
    checkbox_frame.pack(pady=10, padx=10, fill="both", expand=True)
    
    heavy_bleeding = CTkCheckBox(checkbox_frame, text="Heavy",variable=bleeding_var, onvalue="on")
    heavy_bleeding.pack(pady=5, anchor="w")

    light_bleeding = CTkCheckBox(checkbox_frame, text="Light", variable=bleeding_var,onvalue="on")
    light_bleeding.pack(pady=5, anchor="w")

    spotting = CTkCheckBox(checkbox_frame, text="Spotting",variable=bleeding_var,onvalue="on")
    spotting.pack(pady=5, anchor="w")

    submit_button = CTkButton(bleeding_form, text="Submit", command=submit_bleeding)
    submit_button.pack(pady=10, padx=10)

    bleeding_form.mainloop()
    
#pain form    
def open_pain_form():

    pain_form=CTkToplevel(app)
    pain_form.title("Pain form")
    pain_form.transient(app)
    pain_var= StringVar(value="off")
    
    def submit_pain():
        Cramps = cramps.get()
        Headache= headache.get()
        Migraine = migraine.get()
        Ovulation = ovulation.get()
        Backache = backache.get()
        
        
        pain_options=sum([Cramps=="on",Headache=="on",Migraine=="on",Ovulation=="on",Backache=="on"])
        
        if pain_options>1:
            messagebox.showerror("Error","Choose one option")
        elif Cramps=="on" :
            pain_var='Cramps'
           
        elif Headache=="on":
            pain_var='Headache'
          
        elif Migraine=="on":
            pain_var="Migraine"
          
        elif Ovulation=="on":
            pain_var="Ovulation"
      
        elif Backache=="on":
            pain_var="Backache"
        
        
        query_check = "SELECT * FROM period WHERE Period_date=%s"
        cursor.execute(query_check, (selected_date_var,))
        result=cursor.fetchall()
        
        if result:
        # Date exists, update the record
           query_update = "UPDATE period SET Pain = %s WHERE Period_date = %s"
           cursor.execute(query_update, (pain_var, selected_date_var))
        else:
        # Date does not exist, insert a new record
           query_insert = "INSERT INTO period (Period_date, Pain) VALUES (%s, %s)"
           cursor.execute(query_insert, (selected_date_var, pain_var))
    
        db.commit()
    
        messagebox.showinfo("Submitted", "Your Info has been submitted")
        pain_form.destroy()

        print("Data updated successfully" if result else "Data added successfully")
        print("data added successfully")
        
    
    #create the checkboxes for the types of bleeding
    checkbox_frame=CTkFrame(pain_form)
    checkbox_frame.pack(pady=10,padx=10,fill="both",expand=True)
    
    cramps=CTkCheckBox(checkbox_frame,text="Cramps",variable=pain_var,onvalue="on")
    cramps.pack(pady=5,anchor="w")
    
    headache=CTkCheckBox(checkbox_frame,text="Headache",variable=pain_var,onvalue="on")
    headache.pack(pady=5,anchor="w")
    
    migraine=CTkCheckBox(checkbox_frame,text="Migraine",variable=pain_var,onvalue="on")
    migraine.pack(pady=5,anchor="w")
    
    ovulation=CTkCheckBox(checkbox_frame,text="Ovulation pain",variable=pain_var,onvalue="on")
    ovulation.pack(pady=5,anchor="w")
    
    backache=CTkCheckBox(checkbox_frame,text="Backache",variable=pain_var,onvalue="on")
    backache.pack(pady=5,anchor="w")
    
    #create submit button
    submit_button=CTkButton(pain_form,text="Submit",command=submit_pain)
    submit_button.pack(pady=10,padx=10)
    
    pain_form.mainloop()
#mood form    
def open_mood_form():
    mood_form=CTkToplevel(app)
    mood_form.title("Mood form")
    mood_form.transient(app)
    
    mood_var=StringVar(value="off")
    def submit_mood():
        Happy = happy.get()
        Sad = sad.get()
        Stressed= stressed.get()
        Fine = fine.get()
        Angry = angry.get()
        Tired= tired.get()
        
        total_mood=sum([Happy=="on",Sad=="on",Stressed=="on",Fine=="on",Angry=="on",Tired=="on"])
        if total_mood > 1:
            messagebox.showerror("Error","Choose one option")
        elif Happy=="on" :
            mood_var='Happy'
           
        elif Sad=="on":
            mood_var='Sad'
            
        elif Stressed=="on":
            mood_var="Stressed"
           
        elif Fine=="on":
            mood_var="Fine"
            
        elif Angry=="on":
            mood_var="Angry"
            
        elif Tired=="on":
            mood_var="Tired"
            
   # adding data to the database
        
        query_check = "SELECT * FROM period WHERE Period_date=%s"
        cursor.execute(query_check, (selected_date_var,))
        result=cursor.fetchall()
        
        if result:
        # Date exists, update the record
           query_update = "UPDATE period SET Mood = %s WHERE Period_date = %s"
           cursor.execute(query_update, (mood_var, selected_date_var))
        else:
        # Date does not exist, insert a new record
           query_insert = "INSERT INTO period (Period_date, Mood) VALUES (%s, %s)"
           cursor.execute(query_insert, (selected_date_var, mood_var))
    
        db.commit()
    
        messagebox.showinfo("Submitted", "Your Info has been submitted")
        mood_form.destroy()

        print("Data updated successfully" if result else "Data added successfully")
        print("data added successfully")
    
    
    #create the checkboxes for the types of moods
    checkbox_frame=CTkFrame(mood_form)
    checkbox_frame.pack(pady=10,padx=10,fill="both",expand=True)
    
    happy=CTkCheckBox(checkbox_frame,text="Happy",variable=mood_var,onvalue="on")
    happy.pack(pady=5,anchor="w")
    
    sad=CTkCheckBox(checkbox_frame,text="Sad",variable=mood_var,onvalue="on")
    sad.pack(pady=5,anchor="w")
    
    stressed=CTkCheckBox(checkbox_frame,text="Stressed",variable=mood_var,onvalue="on")
    stressed.pack(pady=5,anchor="w")
    
    fine=CTkCheckBox(checkbox_frame,text="Fine",variable=mood_var,onvalue="on")
    fine.pack(pady=5,anchor="w")
    
    angry=CTkCheckBox(checkbox_frame,text="Angry",variable=mood_var,onvalue="on")
    angry.pack(pady=5,anchor="w")
    
    tired=CTkCheckBox(checkbox_frame,text="Tired",variable=mood_var,onvalue="on")
    tired.pack(pady=5,anchor="w")
    
    #create submit button
    submit_button=CTkButton(mood_form,text="Submit", command=submit_mood)
    submit_button.pack(pady=10,padx=10)
    
    mood_form.mainloop()
#craving form    
def open_craving_form():
    craving_form=CTkToplevel(app)
    craving_form.title("Cravings form")
    craving_form.transient(app)
    craving_var=StringVar(value="off")
    
    def submit_craving():
        Salty = salty.get()
        Sweet = sweet.get()
        Spicy= spicy.get()
        
        total_craving=sum([Salty=="on",Spicy=="on",Sweet=="on"])

        if total_craving> 1:
            messagebox.showerror("Error","Choose one option")
        
        elif Salty=="on" :
            craving_var='Salty'
           
        elif Sweet=="on":
            craving_var='Sweet'
            
        elif Spicy=="on":
            craving_var="Spicy"
            
       
        
        query_check = "SELECT * FROM period WHERE Period_date=%s"
        cursor.execute(query_check, (selected_date_var,))
        result=cursor.fetchone()
        
        if result:
        # Date exists, update the record
           query_update = "UPDATE period SET Craving = %s WHERE Period_date = %s"
           cursor.execute(query_update, (craving_var, selected_date_var))
        else:
        # Date does not exist, insert a new record
           query_insert = "INSERT INTO period (Period_date, Craving) VALUES (%s, %s)"
           cursor.execute(query_insert, (selected_date_var, craving_var))
    
        db.commit()
    
        messagebox.showinfo("Submitted", "Your Info has been submitted")
        craving_form.destroy()

        print("Data updated successfully" if result else "Data added successfully")
        print("data added successfully")
    
    #create the checkboxes for the types of cravings
    checkbox_frame=CTkFrame(craving_form)
    checkbox_frame.pack(pady=10,padx=10,fill="both",expand=True)
    
    salty=CTkCheckBox(checkbox_frame,text="Salty" ,variable=craving_var,onvalue="on")
    salty.pack(pady=5,anchor="w")
    
    sweet=CTkCheckBox(checkbox_frame,text="Sweet",variable=craving_var,onvalue="on")
    sweet.pack(pady=5,anchor="w")
    
    spicy=CTkCheckBox(checkbox_frame,text="spicy",variable=craving_var,onvalue="on")
    spicy.pack(pady=5,anchor="w")
    
    #create submit button
    submit_button=CTkButton(craving_form,text="Submit",command=submit_craving)
    submit_button.pack(pady=10,padx=10)
 
    craving_form.mainloop()
 
def open_temp_form():
    temp_form=CTkToplevel(app)
    temp_form.title("Temperature form")
    temp_form.transient(app)
    temp_var=StringVar(value="off")
    
    def submit_temp():
        Hot = hot.get()
        Cold= cold.get()
        Normal = normal.get()
        
        total_temp=sum([Hot=="on",Cold=="on",Normal=="on"])
       
        if total_temp> 1:
            messagebox.showerror("Error","Choose one option")
        elif Hot :
            temp_var='Hot'
            
        elif Cold:
            temp_var='Cold'
            
        elif Normal:
            temp_var="Normal"
           
        query_check = "SELECT * FROM period WHERE Period_date=%s"
        cursor.execute(query_check, (selected_date_var,))
        result=cursor.fetchall()
        
        if result:
        # Date exists, update the record
           query_update = "UPDATE period SET Temperature = %s WHERE Period_date = %s"
           cursor.execute(query_update, (temp_var, selected_date_var))
        else:
        # Date does not exist, insert a new record
           query_insert = "INSERT INTO period (Period_date, Temperature) VALUES (%s, %s)"
           cursor.execute(query_insert, (selected_date_var, temp_var))
    
        db.commit()
    
        messagebox.showinfo("Submitted", "Your Info has been submitted")
        temp_form.destroy()

        print("Data updated successfully" if result else "Data added successfully")
        print("data added successfully")
        
     
    #create the checkboxes for the types of bleeding
    checkbox_frame=CTkFrame(temp_form)
    checkbox_frame.pack(pady=10,padx=10,fill="both",expand=True)
    
    hot=CTkCheckBox(checkbox_frame,text="Hot",variable=temp_var,onvalue="on")
    hot.pack(pady=5,anchor="w")
    
    normal=CTkCheckBox(checkbox_frame,text="Normal",variable=temp_var,onvalue="on")
    normal.pack(pady=5,anchor="w")
    
    cold=CTkCheckBox(checkbox_frame,text="Cold",variable=temp_var,onvalue="on")
    cold.pack(pady=5,anchor="w")
    
    #create submit button
    submit_button=CTkButton(temp_form,text="Submit",command=submit_temp)
    submit_button.pack(pady=10,padx=10)
 
    temp_form.mainloop()
#notes form

def open_notes_form():
    notes_form = CTkToplevel(app)
    notes_form.title("Notes Form")
    notes_form.transient(app)

    def submit_notes():
        note_text = notes_textbox.get("1.0", "end-1c")
         
        query_check = "SELECT * FROM period WHERE Period_date=%s"
        cursor.execute(query_check, (selected_date_var,))
        result=cursor.fetchone()
        
        if result:
        # Date exists, update the record
           query_update = "UPDATE period SET Notes = %s WHERE Period_date = %s"
           cursor.execute(query_update, ( note_text, selected_date_var))
        else:
        # Date does not exist, insert a new record
           query_insert = "INSERT INTO period (Period_date, Notes) VALUES (%s, %s)"
           cursor.execute(query_insert, (selected_date_var, note_text))
    
        db.commit()
    
        messagebox.showinfo("Submitted", "Your Info has been submitted")
        notes_form.destroy()

        print("Data updated successfully" if result else "Data added successfully")
        print("data added successfully")

    notes_label = CTkLabel(notes_form, text="Enter your notes:", font=("Arial", 14))
    notes_label.pack(pady=10)

    notes_textbox = CTkTextbox(notes_form, width=400, height=200)
    notes_textbox.pack(pady=10, padx=10)

    submit_button = CTkButton(notes_form, text="Submit", command=submit_notes)
    submit_button.pack(pady=10)

    notes_form.mainloop()

#chart tab
def generate_chart():
 
    # Fetch data from the SQL table
    query = "SELECT Period_date, Bleeding_type, Pain, Mood, Craving FROM period"
    cursor.execute(query)
    results = cursor.fetchall()

    # Close database connection
    cursor.close()
    db.close()

    # Prepare data for the table
    dates = []
    bleeding_types = []
    pain_levels = []
    moods = []
    cravings = []

    for row in results:
        period_date, bleeding, pain, mood, craving = row
        dates.append(period_date)
        bleeding_types.append(bleeding if bleeding else "None")
        pain_levels.append(pain if pain else "None")
        moods.append(mood if mood else "None")
        cravings.append(craving if craving else "None")

    # Format data into the table structure
    cell_text = list(zip(bleeding_types, pain_levels, moods, cravings, dates))

    fig, ax = plt.subplots()
    ax.axis('tight')
    ax.axis('off')

    table = ax.table(cellText=cell_text, colLabels=['Bleeding', 'Pain', 'Mood', 'Craving', 'Date'], loc="center")

    table.auto_set_font_size(False)
    table.set_fontsize(10)

    plt.show()

# status tab

def status():
    cursor = db.cursor()

# Fetch past period dates
    
    # Get start and end dates per month
    cursor.execute("""
        SELECT MONTH(Period_date) AS Month, 
               MIN(Period_date) AS Start_Date, 
               MAX(Period_date) AS End_Date 
        FROM period 
        GROUP BY MONTH(Period_date) 
        ORDER BY Start_Date
    """)
    
    month_ranges = cursor.fetchall()
    cursor.close()
    end_dates = [row[2] for row in month_ranges]  # Extract only the End Dates
    start_dates=[row[1] for row in month_ranges]
# Ensure there are enough recorded cycles
    if len(end_dates) < 2:
        avg_cycle_length = "N/A"
        next_period_date = "N/A"
        status_text="Not enough data for accurate predictions."
    else:
        period_lengths = [(end_dates[i]-start_dates[i]).days for i in range(len(month_ranges))]
        avg_period_length = sum(period_lengths) / len(period_lengths)
        cycle_lengths = [(end_dates[i+1] - end_dates[i ]).days for i in range(len(end_dates) - 1)]
        avg_cycle_length = sum(cycle_lengths) //len(cycle_lengths)
        last_period_end = end_dates[2]  # Most recent recorded period
        next_period_date = last_period_end + timedelta(days=int(avg_cycle_length))
    

 
# Display insights
  
   
    status_text = f"""
    Average Period Length: {avg_period_length:.1f} days
    Average Cycle Length: {avg_cycle_length:.1f} days
     Next Period Date: {next_period_date.strftime("%Y-%m-%d") if next_period_date != "N/A" else "Insufficient Data"}
    """
    
    stats_label.configure(text=status_text)




#GUI components

# Main Label
main_label = CTkLabel(master=app, text="Stream", font=("Arial", 35), text_color="White", bg_color="#194569", width=600, height=60, compound=LEFT)
main_label.pack(fill="x", pady=(10, 0))

# Tabview
tabview = CTkTabview(master=app, fg_color="#5F84A2", width=550, height=400)
tabview.pack(padx=20, pady=20, fill="both", expand=True)

tabview.add("Add data")
tabview.add("Chart")
tabview.add("Stats")

# Add Data Tab
pain_button = CTkButton(master=tabview.tab("Add data"), text="Pain", command=open_pain_form, width=200, height=80, font=("Helvetica", 18))
pain_button.place(x=250, y=100)

bleeding_button = CTkButton(master=tabview.tab("Add data"), text="Bleeding", command=open_bleeding_form, width=200, height=80, font=("Helvetica", 18))
bleeding_button.place(x=550, y=100)

mood_button = CTkButton(master=tabview.tab("Add data"), text="Mood", command=open_mood_form, width=200, height=80, font=("Helvetica", 18))
mood_button.place(x=850, y=100)

craving_button = CTkButton(master=tabview.tab("Add data"), text="Cravings", command=open_craving_form, width=200, height=80, font=("Helvetica", 18))
craving_button.place(x=250, y=300)

notes_button = CTkButton(master=tabview.tab("Add data"), text="Notes", command=open_notes_form, width=200, height=80, font=("Helvetica", 18))
notes_button.place(x=550, y=300)

temperature_button = CTkButton(master=tabview.tab("Add data"), text="Temperature", command=open_temp_form, width=200, height=80, font=("Helvetica", 18))
temperature_button.place(x=850, y=300)

# Chart Tab
chart_label = CTkLabel(master=tabview.tab("Chart"), text="Chart will be displayed here", font=("Arial", 18), text_color="White")
chart_label.pack(pady=20)

chart_button = CTkButton(master=tabview.tab("Chart"), text="Show recent chart", command=generate_chart, width=200, height=80, font=("Helvetica", 18))
chart_button.pack(pady=10)


# Stats Tab
stats_label = CTkLabel(master=tabview.tab("Stats"), text="Statistics will be displayed here", font=("Arial", 18), text_color="White")
stats_label.pack(pady=20)

stats_button = CTkButton(master=tabview.tab("Stats"), text="Show recent stats", command=status, width=200, height=80, font=("Helvetica", 18))
stats_button.pack(pady=10)

select_date()
app.mainloop()