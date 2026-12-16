from models.repository import Repository
from models.release import Release

docker = Repository("Docker", "moby", "https://github.com/moby/moby")
ansible = Repository("Ansible", "ansible", "https://github.com/ansible/ansible")

docker_release_28_0 = Release("v28.0.0", "Docker Engine 28.0.0", "2026-01-15", "https://github.com/moby/moby/releases/tag/v28.0.0", docker)
docker_release_27_5 = Release("v27.5.0", "Docker Engine 27.5.0", "2025-12-10", "https://github.com/moby/moby/releases/tag/v27.5.0", docker)
docker_release_27_4 = Release("v27.4.0", "Docker Engine 27.4.0", "2025-11-15", "https://github.com/moby/moby/releases/tag/v27.4.0", docker)

docker_releases = [docker_release_28_0, docker_release_27_5, docker_release_27_4]

#print(docker.name)
#print(ansible.name)

#docker.display_info()
#ansible.display_info()

#print(docker.get_full_name())
#print(ansible.get_full_name())

docker.update_url("https://github.com/cy/cy")
ansible.update_url("https://github.com/ansible/ansible2")
#docker.display_info()
#ansible.display_info()

docker_info = docker.get_repository_info()

#print(docker_info)
#print(docker_info["name"])
#print(docker_info["url"])

for docker_release in docker_releases:
    print(docker_release.get_release_info())
