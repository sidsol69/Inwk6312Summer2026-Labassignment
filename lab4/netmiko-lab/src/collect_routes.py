import yaml
import logging
from netmiko import Netmiko

# Logger setup
logging.basicConfig(
    filename='routes.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

hosts_data = yaml.load(open('lab_hosts.yml'), Loader=yaml.SafeLoader)

for host in hosts_data["hosts"]:
    try:
        net_connect = Netmiko(
            host=host["name"],
            username=host["username"],
            password=host["password"],
            port=host["port"],
            device_type=host["type"]
        )

        logger.info(f"Connected to {host['name']} to collect routes")

        route_output = net_connect.send_command("show ip route", use_textfsm=True)
        net_connect.disconnect()

        print(f"\n{'='*60}")
        print(f"Routing Table for {host['hostname']} ({host['name']})")
        print(f"{'='*60}")
        print(f"{'Protocol':<12} {'Network':<20} {'Distance':<12} {'Metric'}")
        print("-" * 60)

        if isinstance(route_output, list):
            for route in route_output:
                print(f"{route.get('protocol',''):<12} {route.get('network',''):<20} {route.get('distance',''):<12} {route.get('metric','')}")
            logger.info(f"Retrieved {len(route_output)} routes from {host['name']}")
        else:
            print(route_output)
            logger.warning(f"Could not parse routes from {host['name']} with TextFSM")

    except Exception as e:
        logger.error(f"Failed on {host['name']}: {str(e)}")
        print(f"ERROR on {host['name']}: {str(e)}")
