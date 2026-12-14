from models.repository import Repository

docker = Repository("Docker", "moby", "https://github.com/moby/moby")
ansible = Repository("Ansible", "ansible", "https://github.com/ansible/ansible")

print(docker.name)
print(ansible.name)

docker.display_info()
ansible.display_info()

print(docker.get_full_name())
print(ansible.get_full_name())

docker.update_url("https://github.com/cy/cy")
ansible.update_url("https://github.com/ansible/ansible2")
docker.display_info()
ansible.display_info()
