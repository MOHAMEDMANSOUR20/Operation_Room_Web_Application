import mysql.connector
from flask import Flask, redirect, url_for, request, render_template

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="mysql",
    database="try"
)
mycursor = mydb.cursor()
app = Flask(__name__)


@app.route('/')
def Home_Page():
    return render_template('Home.html')


@app.route('/adddoctor', methods=['POST', 'GET'])
def adddoctor():
    if request.method == 'POST':
        F_name = request.form['F_name']
        SSN = request.form['SSN']
        print(F_name, id)
        sql = "INSERT INTO staff (F_name,SSN) VALUES (%s,%s)"
        val = (F_name, SSN)
        mycursor.execute(sql, val)
        mydb.commit()
        return render_template('Add_Doctor.html')
    else:
        return render_template('Add_Doctor.html')


@app.route('/viewdoctor')
def viewdoctor():
    mycursor.execute("SELECT F_name, SSN FROM staff")
    myresult = mycursor.fetchall()
    return render_template('View_Doctor.html', tableData=myresult)


@app.route('/ContactUs')
def ContactUs():
    return render_template('Contact_us.html')


@app.route('/viewpatient')
def viewpatient():
    mycursor.execute("SELECT F_name, SSN FROM patient")
    myresult = mycursor.fetchall()
    return render_template('View_Patient.html', tableData=myresult)


@app.route('/addpatient', methods=['POST', 'GET'])
def addpatient():
    if request.method == 'POST':
        F_name = request.form['F_name']
        SSN = request.form['SSN']
        sql = "INSERT INTO patient (F_name,SSN) VALUES (%s,%s)"
        val = (F_name, SSN)
        mycursor.execute(sql, val)
        mydb.commit()
        return render_template('Add_Patient.html')
    else:
        return render_template('Add_Patient.html')


@app.route('/viewadmin')
def viewadmin():
    return render_template('Addmin.html')


@app.route('/signUp', methods=['POST', 'GET'])
def signUp():
    if request.method == 'POST':
        U_name = request.form['U_name']
        password1 = request.form['pass1']
        password2 = request.form['pass2']
        if password2 == password1:
            sql = "INSERT INTO signin(UserName, PASSWORD) VALUES ( %s, %s)"
            val = (U_name, password2)
            mycursor.execute(sql, val)
            mydb.commit()
            return render_template('Sign_in.html', wr="Account is successfully created, Sign in to continue!")
        else:
            return render_template('Sign_up.html', wrr="Password is not repeated correctly!!!")
    else:
        return render_template('Sign_up.html')


@app.route('/signIn', methods=['POST', 'GET'])
def signIn():
    if request.method == 'POST':
        U_name = request.form['U_name']
        password = request.form['pass']
        try:
            sql = "SELECT UserName FROM signin WHERE PASSWORD = %s"
            val = (password,)
            mycursor.execute(sql, val)
            myresult = mycursor.fetchone()
            if myresult[0] == U_name:
                return render_template('adminChoose.html', succ="Confirmed")
            else:
                return render_template('Sign_in.html', wrp="Wrong Username!!!")
        except:
            return render_template('Sign_in.html', wra="Wrong Password!!!")
    else:
        return render_template('Sign_in.html')


@app.route('/addschedual', methods=['POST', 'GET'])
def addschedual():
    if request.method == 'POST':
        S_name = request.form['S_name']
        P_name = request.form['P_name']
        S_SSN = request.form['S_SSN']
        P_SSN = request.form['P_SSN']
        R_no = request.form['R_NO']
        cost = request.form['O_Cost']
        time = request.form['O_Date']
        o_name = request.form['O_Name']
        sql = "INSERT INTO operate_at(SSN_Patient,SSN_Staff,S_name,P_name,Room_NO,Cost,Time,Operation_Name ) VALUES ( %s,%s,%s,%s,%s,%s,%s,%s)"
        val = (P_SSN, S_SSN, S_name, P_name, R_no, cost, time, o_name)
        mycursor.execute(sql, val)
        mydb.commit()
        return render_template('Add_Schedule.html')
    else:
        return render_template('Add_Schedule.html')


@app.route('/viewoperations')
def viewoperations():
    mycursor.execute(
        "SELECT P_name, S_name, SSN_Patient,	SSN_Staff, Room_NO,	Cost,	Time,	Operation_Name FROM operate_at")
    myresult = mycursor.fetchall()
    return render_template('Schedule.html', tableData=myresult)


@app.route('/viewadminchoices')
def viewadminchoices():
    return render_template('adminChoose.html')


if __name__ == '__main__':
    app.run()
