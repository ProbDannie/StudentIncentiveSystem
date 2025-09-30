import click, pytest, sys
from flask.cli import with_appcontext, AppGroup

from App.database import db, get_migrate
from App.models import User, Student, Staff, Request
from App.main import create_app
from App.controllers import ( create_user, get_all_users_json, get_all_users, initialize )


# This commands file allow you to create convenient CLI commands for testing controllers

app = create_app()
migrate = get_migrate(app)

# This command creates and initializes the database
@app.cli.command("init", help="Creates and initializes the database")
def init():
    initialize()
    bob = Student(student_id='123', username='bob', hours='40', password='bobpass')
    alice = Student(student_id='124',username='alice', hours='12', password='alicepass')
    john = Student(student_id='125', username='john', hours='50', password='johnpass')
    sarah = Student(student_id='126', username='sarah', hours='28', password='sarahpass')
    mike = Student(student_id='127', username='mike', hours='45', password='mikepass')
    emma = Student(student_id='128', username='emma', hours='31', password='emmapass')
    david = Student(student_id='129', username='david', hours='18', password='davidpass')
    lucy = Student(student_id='130', username='lucy', hours='22', password='lucypass')
    ryan = Student(student_id='131',username='ryan', hours='36', password='ryanpass')
    zoe = Student(student_id='132', username='zoe', hours='14', password='zoepass')

    sally = Staff(staff_id="456", username='sally', password="sallypass")
    tom = Staff(staff_id="457", username = 'tom', password='tompass')

    
    db.session.add_all([bob, alice, john, sarah, mike, emma, david, lucy, ryan, zoe, sally, tom])
    db.session.commit()
    print('database intialized')

    update_all_accolades()




# @app.cli.command("view-leaderboard", help="lets user view the leaderbaord")
def view_leaderboard():
   print("==========================================================================\n")
   print("\t\t Gold Accolade - 50 Hours\t\t\n")
   students_over_50 = Student.query.filter(Student.hours >= 50).all()
   for s in students_over_50:
    print(s)

   print("==========================================================================\n")
   print("\t\t Silver Accolade - 25 Hours\t\t\n")
   students_over_25 = Student.query.filter((Student.hours >= 25) & (Student.hours < 50)).all()
   for s in students_over_25:
    print(s)
   print("=============================================================================\n")

   print("\t\t Bronze Accolade - 10 Hours\t\t\n")
   students_over_10 = Student.query.filter((Student.hours >=10) & (Student.hours <25) ).all()
   for s in students_over_10:
    print(s)
   print("=============================================================================\n")




@app.cli.command("login", help="allows users to login")
def login():
    while True:
        print("\nPlease Enter:\n")
        choice = input("(1) Student Login\n(2) Staff Login\n(3) View Leaderboard\n(4) Exit\n")

        # ---------------- STUDENT LOGIN ----------------
        if choice == "1":
            print("--- Student Login ---")
            username = input("Enter username: ")
            password = input("Enter password: ")

            student = Student.query.filter_by(username=username).first()
            if student and student.check_password(password):
                print(f'Welcome {username}!')
                while True:
                    sub_choice = input("(1) Request Confirmation of hours\n(2) View Accolades\n(3) View Replies\n(4) Back\n")

                    if sub_choice == "1":
                        print("Select a teacher to request confirmation from:")
                        view_staff()
                        staff_name = input("Enter the staff's username: ")
                        staff = Staff.query.filter_by(username=staff_name).first()
                        if staff:
                            new_request = Request(student_id=student.student_id, staff_id=staff.staff_id)
                            db.session.add(new_request)
                            db.session.commit()
                            print(f"Request sent to {staff.username}")
                        else:
                            print("Staff not found.")


                    elif sub_choice == "2":
                        print("Your Accolades are as follows:")
                        view_accolades(student.student_id)
                        

                    elif sub_choice == "3":
                        view_replies(student.student_id)


                    elif sub_choice == "4":
                        break
                    else:
                        print("Invalid choice")
            else:
                print("No entry found for this student.")

        # ---------------- STAFF LOGIN ----------------
        elif choice == "2":
            print("--- Staff Login ---")
            username = input("Enter username: ")
            password = input("Enter password: ")

            staff = Staff.query.filter_by(username=username).first()
            if staff and staff.check_password(password):
                print(f'Welcome {username}!')
                while True:
                    sub_choice = input("(1) Log Student Hours\n(2) View Requests\n(3) Back\n")

                    if sub_choice == "1":
                        id = input("Enter the student ID number\n")
                        hours = int(input("Enter the hours to be added to their record\n"))
                        log_hours(id, hours)
                        # log_hours()  # could reuse your function
                    elif sub_choice == "2":
                        print("Requests:")
                        view_requests(staff.staff_id)

                    elif sub_choice == "3":
                        break
                    else:
                        print("Invalid choice")
            else:
                print("No entry found for this staff.")

        # ---------------- VIEW LEADERBOARD ----------------
        elif choice == "3":
            view_leaderboard()

        # ---------------- EXIT ----------------
        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")




        

'''
User Commands
'''

# Commands can be organized using groups

# create a group, it would be the first argument of the comand
# eg : flask user <command>
user_cli = AppGroup('user', help='User object commands') 

# Then define the command and any parameters and annotate it with the group (@)
@user_cli.command("create", help="Creates a user")
@click.argument("username", default="rob")
@click.argument("password", default="robpass")
def create_user_command(username, password):
    create_user(username, password)
    print(f'{username} created!')

# this command will be : flask user create bob bobpass

@user_cli.command("list", help="Lists users in the database")
@click.argument("format", default="string")
def list_user_command(format):
    if format == 'string':
        print(get_all_users())
    else:
        print(get_all_users_json())

app.cli.add_command(user_cli) # add the group to the cli

'''
Test Commands
'''

test = AppGroup('test', help='Testing commands') 

@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))
    

app.cli.add_command(test)



def view_requests(staff_id):
    staff_member = Staff.query.filter_by(staff_id=staff_id).first()

    if staff_member:
        staff_requests = Request.query.filter_by(staff_id=staff_member.staff_id).all()
        for req in staff_requests:
            print(f"Request ID: {req.id}\n")
            print(f"Student: {req.student.username} Student ID: ({req.student.student_id}) Student Hours :({req.student.hours}) \n")
            print(f"Confirm Hours?\n")
            choice = input("(1) to confirm\n(2)to reject\n")
        if not staff_requests:
            print("No requests found")

            if(choice =="1"):
                req.status = "Approved"
                print("Approved!\n")
                req.hours = req.student.hours
                db.session.commit()
            elif(choice == "2"):
                req.status = "Rejected"
                print("Rejected!\n")
                db.session.commit()


def view_replies(student_id):
    student = Student.query.filter_by(student_id=student_id).first()

    if student:
        replies = Request.query.filter_by(student_id=student.student_id).all()
        for req in replies:
            print(f"Request ID: {req.id}\n")
            print(f"Student: {req.student.username} Student ID: ({req.student.student_id}) Status:({ req.status}) Student Hours :({req.student.hours}) \n")
            print("This message will be deleted after you exit\n")
            db.session.delete(req)  # mark it for deletion
            db.session.commit()     # commit the deletion
    if not replies: 
        print("No replies found")




def view_students():
    students = Student.query.all()
    for s in students:
        print(s)



def view_staff():
    staff = Staff.query.all()
    for s in staff:
        print(s)



def update_all_accolades():
    for student in Student.query.all():
        student.update_accolades()
    db.session.commit()



def log_hours(id, hours):
    print(f"{hours} hours will be added to {id}'s log")

    student = Student.query.filter_by(student_id=id).first()

    if not student:
        print(f"No student found with ID {id}")
        return

    student.hours += hours
    db.session.commit()
    student.update_accolades()

    print(f"{hours} hours have been added to {student.username}'s log. "
          f"New total: {student.hours} hours.")





def view_accolades(student_id):
    """View a student's accolade by their student ID."""
    student = Student.query.filter_by(student_id=student_id).first()
    
    if not student:
        print(f"No student found with ID {student_id}")
        return
    
    print(f"{student.username}'s Accolade: {student.accolade}")

