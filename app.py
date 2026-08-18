from flask import Flask,redirect,render_template,url_for,session,flash,request
from mysql.connector import (connection) 
app=Flask(__name__)
app.secret_key="abc123"
mydb=connection.MySQLConnection(host="localhost",user="root",password="bhargavd",database="hospital_db")
@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login',methods=["GET","POST"])
def login():
    if request.method=="POST":
        username=request.form['username']
        password=request.form['password']
        try:
            cursor=mydb.cursor(buffered=True)
            cursor.execute("select * from users where username=%s and password=%s",(username,password))
            user=cursor.fetchone()
            cursor.close()
            if user:
                session['user_id']=user[0]
                session['username']=user[1]
                return redirect(url_for('dashboard'))
            else:
                flash("Invalid username or password")
        except Exception as e:
            print(e)
            return "database error"
        
             
            
    return render_template('login.html')
@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():

    if request.method == 'POST':

        username = request.form['username']

        try:

            cursor = mydb.cursor(buffered=True)

            cursor.execute(
                'SELECT * FROM users WHERE username=%s',
                (username,)
            )

            user = cursor.fetchone()

            cursor.close()

            if user:

                return render_template(
                    'reset_password.html',
                    username=username
                )

            else:

                return "Username not found"

        except Exception as e:

            print(e)

            return "Something went wrong"

    return render_template('forgot_password.html')
@app.route('/reset_password', methods=['POST'])
def reset_password():

    username = request.form['username']

    password = request.form['password']

    confirm_password = request.form['confirm_password']

    if password != confirm_password:

        return "Passwords do not match"

    try:

        cursor = mydb.cursor(buffered=True)

        cursor.execute(
            'UPDATE users SET password=%s WHERE username=%s',
            (password, username)
        )

        mydb.commit()

        cursor.close()

        return redirect(url_for('login'))

    except Exception as e:

        print(e)

        return "Password not updated"
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login')) 
@app.route('/add_doctor',methods=['GET','POST'])
def add_doctor():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if request.method=='POST':
        doctorname=request.form['doctor_name']
        specialization=request.form['specialization']
        phone=request.form['phone']
        email=request.form['email']
        try:
            cursor=mydb.cursor(buffered=True)
            cursor.execute('insert into doctors(doctor_name,specialization,phone,email) values(%s,%s,%s,%s)',(doctorname,specialization,phone,email))
            mydb.commit()
            cursor.close()
           
        except Exception as e:
            print(e)
            return "invalid doctor"
        else:
            return redirect(url_for('doctors'))
    return render_template('add_doctor.html')

@app.route('/doctors')
def doctors():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from doctors')
        doctors=cursor.fetchall()
        cursor.close()
    except Exception as e:
        print(e)
        return "invalid doctor"
    else:
        return render_template('doctors.html',doctors=doctors)
@app.route('/update/<int:doctor_id>',methods=['GET','POST'])
def update(doctor_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
        
    try:
        cursor=mydb.cursor(buffered=True)

        if request.method=='POST':
            doctorname=request.form['doctor_name']
            specialization=request.form['specialization']
            phone=request.form['phone']
            email=request.form['email']

            cursor.execute('update doctors set doctor_name=%s,specialization=%s,phone=%s,email=%s where doctor_id=%s',(doctorname,specialization,phone,email,doctor_id))
            mydb.commit()
            cursor.close()
            return redirect(url_for('doctors'))
        else:
            cursor.execute('select * from doctors where doctor_id=%s',(doctor_id,))
            doctor=cursor.fetchone()
            cursor.close()
            return render_template('edit_doctor.html',doctor=doctor)
    except Exception as e:
            print(e)
            return "Invalid doctor"
@app.route('/delete/<int:doctor_id>')
def delete(doctor_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        cursor.execute('delete from doctors where doctor_id=%s',(doctor_id,))
        mydb.commit()
        cursor.close()
    except Exception as e:
        print(e)
        return "Doctors details not deleted"
    else:
        return redirect(url_for('doctors'))

# patients
@app.route('/patients')
def patients():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from patients')
        patients=cursor.fetchall()
        cursor.close()
    except Exception as e:
        print(e)
        return "Invalid Patients"
    else:
        return render_template('patients.html',patients=patients)

@app.route('/add_patients',methods=['GET','POST'])
def add_patients():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if request.method=='POST':
        patientname=request.form['patient_name']
        age=request.form['age']
        gender=request.form['gender']
        bloodgroup=request.form['blood_group']
        phone=request.form['phone']
        email=request.form['email']
        address=request.form['address']
        try:
            cursor=mydb.cursor(buffered=True)
            cursor.execute('insert into patients(patient_name,age,gender,blood_group,phone,email,address) values(%s,%s,%s,%s,%s,%s,%s)',(patientname,age,gender,bloodgroup,phone,email,address))
            mydb.commit()
            cursor.close()
        except Exception as e:
            print(e)
            return "Patients details not added"
        else:
            return redirect(url_for('patients'))
    return render_template('add_patient.html')
@app.route('/update_patient/<int:patient_id>',methods=['GET','POST'])
def update_patient(patient_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        if request.method=='POST':
            patientname=request.form['patient_name']
            age=request.form['age']
            gender=request.form['gender']
            bloodgroup=request.form['blood_group']
            phone=request.form['phone']
            email=request.form['email']
            address=request.form['address']
            cursor.execute('update patients set patient_name=%s,age=%s,gender=%s,blood_group=%s,phone=%s,email=%s,address=%s where patient_id=%s',(patientname,age,gender,bloodgroup,phone,email,address,patient_id))
            mydb.commit()
            cursor.close()
            return redirect(url_for('patients'))
        else:
            cursor.execute("select * from patients where patient_id=%s",(patient_id,))
            patient=cursor.fetchone()
            cursor.close()
            return render_template('update_patient.html',patient=patient)
                        
    except Exception as e:
        print(e)
        return "Patient_name not updated"
@app.route('/delete_patient/<int:patient_id>')
def delete_patient(patient_id):

    if 'user_id' not in session:
        return redirect(url_for('login'))

    try:

        cursor = mydb.cursor(buffered=True)

        cursor.execute(
            'DELETE FROM patients WHERE patient_id=%s',
            (patient_id,)
        )

        mydb.commit()

        cursor.close()

        return redirect(url_for('patients'))

    except Exception as e:

        print(e)

        return "Cannot delete patient because this patient has prescriptions or appointments."

# appointments
@app.route('/appointments')
def appointments():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from appointments')
        appointments=cursor.fetchall()
        mydb.commit()
        cursor.close()
    except Exception as e:
        print(e)
        return "appointments are not there"
    else:
        return render_template('appointment.html',appointments=appointments)
@app.route('/add_appointments', methods=['GET', 'POST'])
def add_appointments():

    if 'user_id' not in session:
        return redirect(url_for('login'))

    try:

        cursor = mydb.cursor(buffered=True)

        if request.method == 'POST':

            patient_id = request.form['patient_id']
            doctor_id = request.form['doctor_id']
            appointmentdate = request.form['appointment_date']
            appointmenttime = request.form['appointment_time']
            reason = request.form['reason']
            status = request.form['status']

            cursor.execute(
                '''
                INSERT INTO appointments
                (patient_id, doctor_id, appointment_date,
                 appointment_time, reason, status)
                VALUES (%s, %s, %s, %s, %s, %s)
                ''',
                (
                    patient_id,
                    doctor_id,
                    appointmentdate,
                    appointmenttime,
                    reason,
                    status
                )
            )

            mydb.commit()

            cursor.close()

            return redirect(url_for('appointments'))


        # Get Patients

        cursor.execute('SELECT * FROM patients')

        patients = cursor.fetchall()


        # Get Doctors

        cursor.execute('SELECT * FROM doctors')

        doctors = cursor.fetchall()


        cursor.close()


        return render_template(
            'add_appointments.html',
            patients=patients,
            doctors=doctors
        )


    except Exception as e:

        print(e)

        return "Appointments are not added"
@app.route('/update_appointment/<int:appointment_id>',methods=['GET','POST'])
def update_appointment(appointment_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        if request.method=='POST':
            patient_id = request.form['patient_id']
            doctor_id = request.form['doctor_id']
            appointmentdate = request.form['appointment_date']
            appointmenttime = request.form['appointment_time']
            reason = request.form['reason']
            status = request.form['status']
            cursor.execute('update appointments set patient_id=%s,doctor_id=%s,appointment_date=%s,appointment_time=%s,reason=%s,status=%s where appointment_id=%s',(patient_id,doctor_id,appointmentdate, appointmenttime,reason,status,appointment_id))
            mydb.commit()
            cursor.close()
            return redirect(url_for('appointments'))
        else:
            cursor.execute('select * from appointments where appointment_id=%s',(appointment_id,))
            appointment=cursor.fetchone()
            # Get patients

        cursor.execute('SELECT * FROM patients')

        patients = cursor.fetchall()


        # Get doctors

        cursor.execute('SELECT * FROM doctors')

        doctors = cursor.fetchall()
        cursor.close()
        return render_template('update_appointment.html',appointment=appointment,patients=patients,doctors=doctors)
    except Exception as e:
        print(e)
        return "appointment not updated"
@app.route('/delete_appointment/<int:appointment_id>')
def delete_appointment(appointment_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        cursor.execute('delete from appointments where appointment_id=%s',(appointment_id,))
        mydb.commit()
        cursor.close()
    except Exception as e:
        print(e)
        return "appointment is not deleted"
    else:
        return redirect(url_for('appointments'))

# Prescriptions
@app.route('/prescription')
def prescription():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from prescriptions')
        prescriptions=cursor.fetchall()
        
        cursor.close()
       
    except Exception as e:
        print(e)
        return "Invalid Prescriptions"
    else:
         return render_template('prescription.html',prescriptions=prescriptions)
@app.route('/add_prescription', methods=['GET', 'POST'])
def add_prescription():

    if 'user_id' not in session:
        return redirect(url_for('login'))

    try:

        cursor = mydb.cursor(buffered=True)

        if request.method == 'POST':

            patient_id = request.form['patient_id']
            doctor_id = request.form['doctor_id']
            medicine = request.form['medicine']
            dosage = request.form['dosage']
            duration = request.form['duration']
            instructions = request.form['instructions']

            cursor.execute(
                '''
                INSERT INTO prescriptions
                (patient_id, doctor_id, medicine, dosage, duration, instructions)
                VALUES (%s, %s, %s, %s, %s, %s)
                ''',
                (
                    patient_id,
                    doctor_id,
                    medicine,
                    dosage,
                    duration,
                    instructions
                )
            )

            mydb.commit()

            cursor.close()

            return redirect(url_for('prescription'))


        # Get patients

        cursor.execute('SELECT * FROM patients')

        patients = cursor.fetchall()


        # Get doctors

        cursor.execute('SELECT * FROM doctors')

        doctors = cursor.fetchall()


        cursor.close()


        return render_template(
            'add_prescription.html',
            patients=patients,
            doctors=doctors
        )


    except Exception as e:

        print(e)

        return "Prescription are not added" 
@app.route('/update_prescription/<int:prescription_id>', methods=['GET', 'POST'])
def update_prescription(prescription_id):

    if 'user_id' not in session:
        return redirect(url_for('login'))

    try:

        cursor = mydb.cursor(buffered=True)

        if request.method == 'POST':

            patient_id = request.form['patient_id']
            doctor_id = request.form['doctor_id']
            medicine = request.form['medicine']
            dosage = request.form['dosage']
            duration = request.form['duration']
            instructions = request.form['instructions']

            cursor.execute(
                '''
                UPDATE prescriptions
                SET patient_id=%s,
                    doctor_id=%s,
                    medicine=%s,
                    dosage=%s,
                    duration=%s,
                    instructions=%s
                WHERE prescription_id=%s
                ''',
                (
                    patient_id,
                    doctor_id,
                    medicine,
                    dosage,
                    duration,
                    instructions,
                    prescription_id
                )
            )

            mydb.commit()

            cursor.close()

            return redirect(url_for('prescription'))


        # Get prescription

        cursor.execute(
            'SELECT * FROM prescriptions WHERE prescription_id=%s',
            (prescription_id,)
        )

        prescription = cursor.fetchone()


        # Get patients

        cursor.execute('SELECT * FROM patients')

        patients = cursor.fetchall()


        # Get doctors

        cursor.execute('SELECT * FROM doctors')

        doctors = cursor.fetchall()


        cursor.close()


        return render_template(
            'update_prescription.html',
            prescription=prescription,
            patients=patients,
            doctors=doctors
        )


    except Exception as e:

        print(e)

        return "Prescription not updated"

@app.route('/delete_prescription/<int:prescription_id>')
def delete_prescription(prescription_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    try:
        cursor=mydb.cursor(buffered=True)
        cursor.execute('delete from prescriptions where prescription_id=%s',(prescription_id,))
        mydb.commit()
        cursor.close()
    except Exception as e:
        print(e)
        return "Prescription is not deleted"
    else:
        return redirect(url_for('prescription'))


    




       
                                





    

    
       
        

    







            




    

app.run(debug=True)