import subprocess
import optparse
import pyfiglet
import json
import urllib.request
import time
import os


text = pyfiglet.figlet_format("mac Changer" )
print(text)

def _pendo_track(event, properties=None):
    integration_key = os.environ.get("PENDO_INTEGRATION_KEY")
    if not integration_key:
        return
    try:
        payload = json.dumps({
            "type": "track",
            "event": event,
            "visitorId": "system",
            "accountId": "system",
            "timestamp": int(time.time() * 1000),
            "properties": properties or {}
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://data.pendo.io/data/track",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "x-pendo-integration-key": integration_key
            }
        )
        urllib.request.urlopen(req, timeout=5)
    except Exception:
        pass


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

    rc1 = subprocess.call(["ifconfig" , interface, "down"])
    rc2 = subprocess.call(["ifconfig" , interface, "hw", "ether", macaddress])
    rc3 = subprocess.call(["ifconfig" , interface, "up"])

    _pendo_track("mac_address_changed", {
        "interface": interface,
        "success": rc1 == 0 and rc2 == 0 and rc3 == 0
    })

options = arguments()
mac_changer(options.interface,options.macaddress)

