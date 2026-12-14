class Repository:

    def __init__(self, name, owner, url):
        self.name = name
        self.owner = owner
        self.url = url

    def display_info(self):
        print(f"{self.name}, {self.owner}, {self.url}")

    def get_full_name(self):
        full_name = self.owner + "/" + self.name
        return full_name

    def update_url(self, new_url):
        
        if new_url:
            self.url = new_url
        else:
            print("The url entry is empty and will not be updated")
        
