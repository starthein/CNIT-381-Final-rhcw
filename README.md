## CNIT-381-Final

# Ryan Hawkins & Conrad Webber

This Repositiory will show you how our network was interfaced and how we applied anisble and RESTCONF ontop of it.

Commands to run playbooks:
ansible-playbook playbooks/01_verify_connectivity.yml
ansible-playbook playbooks/02_set_descriptions_and_banner.yml
ansible-playbook playbooks/03_configure_eigrp.yml
ansible-playbook playbooks/04_create_vlans_and_trunks.yml
ansible-playbook playbooks/05_network_services.yml
ansible-playbook playbooks/06_backup_running_config.yml

Start with base configs for connectivy and then can run playbooks 1-6.
- 01_verify_connectivity.yml: Tests connectivity and login to devices.
- 02_set_descriptions_and_banner.yml: Sets interface descriptions and banners on all devices, and sets loopbacks on routers.
- 03_configure_eigrp.yml: Configures EIRGP on the routers.
- 04_create_vlans_and_trunks.yml: Sets up Vlans and trunk ports.
- 05_network_services.yml: Sets up ntp and logging.
- 06_backup_running_config.yml: Backups the files.

RESTCONF Line:
api_url = "https://10.10.10.5/restconf/data/ietf-interfaces:interfaces"

Things to add: 
- plus a line on the RESTCONF script and the pipeline
