

class AdminUserService:
    
    def __init__(self):
        self.mock_users = [
            {
                "name":"saurav",
                "email":"saurav@example.com",
                "password":"2r3r32",
                "orgId":"linux_org"
            }
        ]
        pass

    def create_user(self,  payload):
        for user in  self.mock_users:
            if user["name"] == payload.name.lower():
                return None
            

        newUser = {
            "name": payload.name.lower(),
            "email":payload.email,
            "password" : payload.password,
            "orgId": payload.orgId
        }    
            
        self.mock_users.append(newUser)    
        return newUser