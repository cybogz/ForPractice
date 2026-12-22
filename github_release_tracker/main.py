from models.repository import Repository
from models.release import Release
from services.release_tracker import ReleaseTracker

def display_releases(repository_release: list[Release]) -> None:

    for release in repository_release:
        print(release.get_release_info())


docker = Repository("Docker", "moby", "https://github.com/moby/moby")
ansible = Repository("Ansible", "ansible", "https://github.com/ansible/ansible")
tracker = ReleaseTracker()

docker_release_28_0 = Release("v28.0.0", "Docker Engine 28.0.0", "2026-01-15", "https://github.com/moby/moby/releases/tag/v28.0.0", docker)
docker_release_27_5 = Release("v27.5.0", "Docker Engine 27.5.0", "2025-12-10", "https://github.com/moby/moby/releases/tag/v27.5.0", docker)
docker_release_27_4 = Release("v27.4.0", "Docker Engine 27.4.0", "2025-11-15", "https://github.com/moby/moby/releases/tag/v27.4.0", docker)

docker_releases = [docker_release_28_0, docker_release_27_5, docker_release_27_4]

ansible_release_2_18 = Release("v2.18.0", "Ansible 2.18.0", "2025-11-20", "https://github.com/ansible/ansible/releases/tag/v2.18.0", ansible)
ansible_release_2_17 = Release("v2.17.0", "Ansible 2.17.0", "2025-09-15", "https://github.com/ansible/ansible/releases/tag/v2.17.0", ansible)

ansible_releases = [ansible_release_2_18, ansible_release_2_17]

docker.update_url("https://github.com/cy/cy")
ansible.update_url("https://github.com/ansible/ansible2")


docker_info = docker.get_repository_info()

#display_releases(docker_releases)
#display_releases(ansible_releases)

tracker.add_repository(docker)
tracker.add_repository(ansible)

tracker.display_repositories()

