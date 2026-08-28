import re

def check_case(symptom, output):
    text = f"{symptom} {output}".lower()
    findings = []

    # Rule 1: DHCP / APIPA
    if "169.254." in text or "apipa" in text or "dhcp request failed" in text:
        findings.append({
            "fault": "DHCP failure or unreachable DHCP server",
            "next_command": "Check DHCP service, DHCP pool, and ip helper-address",
            "severity": "High"
        })

    # Rule 2: DNS
    if "could not find host" in text or ("dns" in text and "0.0.0.0" in text):
        findings.append({
            "fault": "DNS configuration or DNS service issue",
            "next_command": "Verify DNS server IP and test ping to the DNS server",
            "severity": "High"
        })

    # Rule 3: Interface down
    if "administratively down" in text or "line protocol is down" in text:
        findings.append({
            "fault": "Network interface is down",
            "next_command": "show ip interface brief",
            "severity": "Critical"
        })

    # Rule 4: Wrong default gateway
    if "default gateway" in text and ("192.168.10.254" in text or "0.0.0.0" in text):
        findings.append({
            "fault": "Incorrect or missing default gateway",
            "next_command": "Verify the client gateway matches the router interface",
            "severity": "High"
        })

    # Rule 5: HTTP service
    if "server reset connection" in text or ("http" in text and "fails" in text):
        findings.append({
            "fault": "HTTP service unavailable or disabled",
            "next_command": "Check Server Services > HTTP",
            "severity": "High"
        })

    # Rule 6: VLAN issue
    if "vlan" in text and ("wrong vlan" in text or "not allowed on trunk" in text or "missing vlan" in text):
        findings.append({
            "fault": "VLAN assignment or trunk configuration issue",
            "next_command": "show vlan brief / show interfaces trunk",
            "severity": "High"
        })

    # Rule 7: ACL issue
    if "acl" in text or "access-list" in text:
        findings.append({
            "fault": "ACL may be blocking required traffic",
            "next_command": "show access-lists",
            "severity": "High"
        })

    # Rule 8: Duplicate IP
    if "duplicate ip" in text or "already used in the network" in text:
        findings.append({
            "fault": "Duplicate IP address",
            "next_command": "Check host IP assignments and ARP/MAC information",
            "severity": "High"
        })

    # Rule 9: Wrong subnet / IP network
    if "wrong subnet" in text or "wrong network" in text or "255.255.0.0" in text:
        findings.append({
            "fault": "Incorrect IP address or subnet mask",
            "next_command": "ipconfig / show ip interface",
            "severity": "High"
        })

    # Rule 10: Routing problem
    if "gateway ping works" in text and "server" in text and ("timeout" in text or "unreachable" in text):
        findings.append({
            "fault": "Possible routing or ACL issue between networks",
            "next_command": "show ip route",
            "severity": "High"
        })

    if not findings:
        findings.append({
            "fault": "No deterministic rule matched",
            "next_command": "Collect more evidence with ipconfig, ping, show ip interface brief, and show ip route",
            "severity": "Medium"
        })

    return findings


def print_findings(findings):
    for i, item in enumerate(findings, start=1):
        print(f"\nFinding {i}")
        print(f"Fault       : {item['fault']}")
        print(f"Next command: {item['next_command']}")
        print(f"Severity    : {item['severity']}")


if __name__ == "__main__":
    print("NetSage AI Rule Checker")
    print("-----------------------")
    symptom = input("Enter symptom: ")
    output = input("Enter show-command / diagnostic output: ")

    results = check_case(symptom, output)
    print_findings(results)
