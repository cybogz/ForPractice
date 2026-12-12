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