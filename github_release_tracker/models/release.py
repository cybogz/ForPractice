class Release:
    """Represents a specific release of the repository"""
    
    def __init__(self, version: str, name: str, published_at: str, url: str) -> None:

        self.version = version
        self.name = name
        self.published_at = published_at
        self.url = url

    def get_release_info(self) -> dict[str, str]:

        release_info = {
            "version": self.version,
            "name": self.name,
            "published_at": self.published_at,
            "url": self.url
        }

        return release_info
        