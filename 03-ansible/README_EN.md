# Infrastructure as Code: Configuration Drift Detection (Ansible)

An educational project demonstrating the use of Ansible for server configuration management and automatic remediation of configuration drift.

## 🎯 Problem
If someone manually deletes the application container or changes server settings, the system goes down. Manual fixes take time and can lead to errors.

## 💡 Solution
An Ansible playbook is written to check if the Docker container with the web application is running. If the container is missing (drift), Ansible automatically starts it, returning the system to its desired state.

## 🛠 Tech Stack
- **Configuration Management:** Ansible
- **Containerization:** Docker, Docker Compose
- **Environment:** Ubuntu Linux (localhost)

## 🚀 How to Reproduce
1. Ensure Ansible is installed (`ansible --version`).
2. Run the playbook in check mode (dry-run):
   `ansible-playbook -i inventory.ini playbook.yml --check -K`
3. **Simulate drift:** manually remove the container:
   `docker rm -f myapp-app-1`
4. Run the playbook to fix the state:
   `ansible-playbook -i inventory.ini playbook.yml -K`
5. Verify that Ansible detected the missing container (status `changed`) and automatically started it.
6. Verify that the application is running again: `curl http://localhost:5000/health`.

## 📸 Evidence
*(Insert your screenshots here)*
1. Ansible output with `changed=2` (drift detection and remediation).
2. `docker ps` and `curl` output confirming the container is running again.

### 📸 Evidence
![Ansible output](screenshots/ansible_changed.png)
![Docker and Healthcheck](screenshots/docker_health.png)
