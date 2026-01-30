from getpass4 import getpass
from dotenv import load_dotenv
import os
from services.auth import AdminAuthentication
from repositories.employee_repo import EmployeeDB

emp_db=EmployeeDB()
admin_auth=AdminAuthentication(emp_db)


load_dotenv()

def adminMenu():
    print('welcome back admin')


def adminLogin():
    password=getpass('Enter your password : ')
    if password==os.getenv('ADMIN_PW'):
        adminMainmenu()
    else:
        print('password is incorrect try to login again')  
        adminLogin()  
def adminMainmenu():
    print('welcome back Admin')
    choice=int(input(''' press 1 for all employee
                         press 2 for manager data
                         press 3 for promotr employee to manager
                         press 4 for assign project to the manager
                         press 5 for see the manager request for employee
                         press 6 for assign employee to manager
                         press 7 for check the update of the  project
                         press 8 for the logout
                         enter your choice:'''))  
    if choice==1:
        emp_datas=admin_auth.db.getAllEmp()
        for emp_data in emp_datas:
            print(f'''
                  employee id :{emp_data[0]}
                  employee name :{emp_data[1]}
                  employee email :{emp_data[2]}
                  employee manager id :{emp_data[4]}''')
    elif choice==2:
        pass
    elif choice==3:
        id=int(input('enter the employee id to promote to manager:'))
        if id in [i[0] for i in admin_auth.db.createEmp()]:
            admin_auth.db.modifyEmptoMgr()
        else:
            print(f'employee with id {id} is not present')    
    elif choice==4:
        pass
    elif choice==5:
        pass
    elif choice==6:
        pass
    elif choice==7:
        pass
    elif choice==8:
        pass
    else:
        print('enter the correct option')
        adminMainmenu()     
    
    
    
    
    