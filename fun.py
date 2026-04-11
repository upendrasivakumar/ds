#Amazon login page
def register():
    n=input("enter name here:-- ")
    e=input("enter email here:-- ")
    ph=int(input("enter phone number here:-- "))
    p=input("enter password here:-- ")
    conp=input("enter conform password here:-- ")
    if p==conp:
        print("User registred successfully")
    else:
        print("password and conform password are not same")
register()

def login():
    email="Siva@gmail.com"
    password="12345678"
    em=input("enter email if here:-- ")
    pa=input("Enter your password here:-- ")
    if email == em and password == pa:
        print("User Logined successfully")
        def dashboard():
            print("Welcome to Amazon Home page:)......")
        dashboard()
    else:
        print("Invalid Logined Details")
login()





