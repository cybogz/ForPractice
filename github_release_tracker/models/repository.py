from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.release import Release

class Repository:
    """Represents a GitHub repository"""
    
    def __init__(self, name: str, owner: str, url: str) -> None:
        self.name = name
        self.owner = owner
        self.url = url
        self.releases: list[Release] = []

    def display_info(self) -> None:
        print(f"{self.name}, {self.owner}, {self.url}")

    def get_full_name(self) -> str:
        full_name = self.owner + "/" + self.name
        return full_name

    def update_url(self, new_url: str) -> None:
        
        if new_url:
            self.url = new_url
        else:
            print("The url entry is empty and will not be updated")
        
    def get_repository_info(self) -> dict[str, str]:

        repository_info = {
            "name": self.name,
            "owner": self.owner,
            "url": self.url
        }

        return repository_info

    def add_release(self, release: "Release") -> None:

        self.releases.append(release)

    def display_releases(self) -> None:

        for release in self.releases:
            print(release.get_release_info())