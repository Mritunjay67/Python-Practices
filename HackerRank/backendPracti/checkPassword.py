correct_password="Mritunjay@123"

def loginPassword(check_pass):
    
        if check_pass==correct_password:
          return "Access granted"
        else:
             return "Wrong Password"

result = loginPassword("Mritunjay@123")
print(result)