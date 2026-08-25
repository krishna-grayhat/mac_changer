import subprocess
import optparse
import pyfiglet
import json
import time
import os
from urllib.request import Request, urlopen


def pendo_track(event_name, properties=None):
    """Send a server-side track event to Pendo."""
    # TODO: Set PENDO_INTEGRATION_KEY environment variable with your Pendo integration key
    integration_key = os.environ.get("PENDO_INTEGRATION_KEY", "")
    if not integration_key:
        return
    try:
        data = json.dumps({
            "type": "track",
            "event": event_name,
            "visitorId": "system",
            "accountId": "system",
            "timestamp": int(time.time() * 1000),
            "properties": properties or {},
        }).encode("utf-8")
        req = Request(
            "https://data.pendo.io/data/track",
            data=data,
            headers={
                "Content-Type": "application/json",
                "x-pendo-integration-key": integration_key,
            },
        )
        urlopen(req, timeout=5)
    except Exception:
        pass


text = pyfiglet.figlet_format("mac Changer" )
print(text)

def arguments():
    parser = optparse.OptionParser(epilog="Example - python3 mac_changer.py -i eth0 -m 00:1a:22:45:33:33")
    parser.add_option("-i", "--interface ", dest="interface", metavar =" " ,help="Interface to change its MAC address")
    parser.add_option("-m" , "--mac ", dest="macaddress", metavar =" ", help="macaddress for changing mac address")
    (options, arguments)= parser.parse_args()
    if not options.interface:
        parser.error("[+] please specify the interface, use --help for more info")
    elif not options.macaddress:
        parser.error("[+] please specify macaddress-value, use --help for more info")
    return options
    


def mac_changer(interface,macaddress):
    print("[+] Changing MAC address for " + interface + " to " + macaddress)

    subprocess.call(["ifconfig" , interface, "down"])
    subprocess.call(["ifconfig" , interface, "hw", "ether", macaddress])
    subprocess.call(["ifconfig" , interface, "up"])

    pendo_track("mac_address_changed", {
        "interface": interface,
        "success": True,
    })

options = arguments()
mac_changer(options.interface,options.macaddress)

