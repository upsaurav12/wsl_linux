

class OrgService:

    def __init__(self):
        self.mock_orgs = [
            {
                "organisation_name": "google_org",
                "organisation_admin_email":"google_admin@gmail.com",
                "organisation_admin_password":"google_password"
            },
            {
                "organisation_name": "microsoft_org",
                "organisation_admin_email":"microsoft_admin@gmail.com",
                "organisation_admin_password":"microsoft_password"
            },
            {
                "organisation_name": "linux_org",
                "organisation_admin_email":"linux_admin@gmail.com",
                "organisation_admin_password":"linux_password"
            }
        ]
        pass


    def get_all_orgs(self) :
        return self.mock_orgs
    

    def get_org(self, name):
        for org in self.mock_orgs:
           if  org["organisation_name"] == name.lower():
               return org

        return KeyError  


    
    def create_org(self, data):
        # Check if org exists
        for org in self.mock_orgs:
            if org["organisation_name"].lower() == data.organisation_name.lower():
                return None

        new_org = {
            "organisation_name": data.organisation_name.lower(),
            "organisation_admin_email": data.organisation_admin_email,
            "organisation_admin_password": data.organisation_admin_password
        }

        self.mock_orgs.append(new_org)

        return new_org
    

    def delete_org(self , name):

        for org in self.mock_orgs:
            if org["organisation_name"] == name.lower():
                self.mock_orgs.remove(org)
                return "organisation was deleted successfully"
        return None


    def update_org(self, name, payload):
        for i, org in enumerate(self.mock_orgs):
            if org["organisation_name"] == name.lower():
                
                newPayload = {
                    "organisation_name": payload.organisation_name.lower(),
                    "organisation_admin_email": payload.organisation_admin_email,
                    "organisation_admin_password": payload.organisation_admin_password
                }

                self.mock_orgs[i] = newPayload   # <-- correctly updates list

                return newPayload

        return None      

