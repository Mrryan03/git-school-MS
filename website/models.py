from .config import * 
from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, firstname="", surname="", email="", password="", id=None):
        self.firstname = firstname
        self.surname = surname
        self.email = email
        self.password = password
        self.id = id


    def register(self):
        sql = "INSERT INTO users (firstname, surname, email, password) VALUES (%s, %s, %s, %s)"
        val = (self.firstname, self.surname, self.email, self.password)
        cursor.execute(sql, val)
        conn.commit()
        
        self.id = cursor.lastrowid
        return True

    def login(self):
        pass

            
        # ##validation
        # if self.fullname == "" or self.password == "":
        #     raise Exception("Fullname or Password must not be empty")
        # elif len(self.password) < 4:
        #     raise Exception("Password must have 4 or more characters")
        # else:
        #     sql = "INSERT INTO users (firstname, password, role) VALUES (%s, %s, %s)"
        #     val = (self.fullname, self.password, self.role)
        #     #save to db            
        #     cursor.execute(sql, val)
        #     conn.commit()
        #     print(cursor.rowcount, "records inserted")