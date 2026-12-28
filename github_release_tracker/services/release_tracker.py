from models.repository import Repository

class ReleaseTracker:

    def __init__(self) -> None:
        
        self.repositories = []

    def add_repository(self, repository: Repository) -> None:

        self.repositories.append(repository)

    def display_repositories(self) -> None:

        for repository in self.repositories:
            repository.display_info()

    def  display_all_releases(self) -> None:

        for repository in self.repositories:
            repository.display_releases()