import yaml
import logging
from jinja2 import Environment, FileSystemLoader
from netmiko import Netmiko

# Logger setup
logging.basicConfig(
    filename='lab_deploy.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

hosts_data = yaml.load(open('lab_hosts.yml'), Loader=yaml.SafeLoader)

env = Environment(loader=FileSystemLoader('.'), trim_blocks=True, lstrip_blocks=True, autoescape=False)
template = env.get_template('lab_config_template.j2')

for host in hosts_data["hosts"]:
    try:
        config = template.render(host=host)

        logger.info(f"Attempting to connect to {host['name']} ({host['hostname']})")
        print(f"\n{'='*50}")
        print(f"Connecting to {host['name']} ({host['hostname']})...")

        net_connect = Netmiko(
            host=host["name"],
            username=host["username"],
            password=host["password"],
            port=host["port"],
            device_type=host["type"]
        )

        logger.info(f"Connected to {host['name']} successfully")
        print(f"Connected to {host['name']} successfully")

        output = net_connect.send_config_set(config.split("\n"))
        print(output)

        logger.info(f"Config pushed to {host['name']} successfully")
        print(f"Config pushed to {host['name']} successfully")

        net_connect.disconnect()
        logger.info(f"Disconnected from {host['name']}")

    except Exception as e:
        logger.error(f"Failed on {host['name']}: {str(e)}")
        print(f"ERROR on {host['name']}: {str(e)}")

print("\nDone! Check lab_deploy.log for details.")
