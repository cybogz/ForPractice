from models.repository import Repository

class ReleaseTracker:

    def __init__(self) -> None:
        
        self.repositories = []

    def add_repository(self, repository: Repository) -> None:

        self.repositories.append(repository)