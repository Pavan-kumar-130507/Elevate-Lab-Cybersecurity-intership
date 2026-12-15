# Cybersecurity Internship – Task 4

# Setup and Use a Firewall on Kali Linux

## 1. Project Overview

The objective of this task is to install, configure, and use a firewall on Kali Linux using UFW (Uncomplicated Firewall). This practical demonstrates how to create firewall rules to allow or block incoming network traffic and manage basic network security.

## 2. Objective

- Understand the concept of firewalls.
- Install and configure UFW on Kali Linux.
- Learn about inbound and outbound traffic filtering.
- View existing firewall rules.
- Create a rule to block incoming traffic on port 23.
- Allow SSH connections on port 22 when required.
- Test firewall configurations.
- Remove temporary firewall rules.
- Understand basic network traffic filtering.

## 3. Tools and Technologies Used

- Kali Linux
- Oracle VirtualBox
- UFW (Uncomplicated Firewall)
- Linux Terminal
- Netcat (Network Testing Tool)
- Internet Connection

## 4. Installation and Configuration Process

### Step 1: Update Kali Linux

Update the package information before installing UFW.

```bash
sudo apt update
```

### Step 2: Install UFW

Install the Uncomplicated Firewall package.

```bash
sudo apt install ufw -y
```

### Step 3: Check UFW Installation

Verify that UFW is installed successfully.

```bash
ufw version
```

### Step 4: Check Existing Firewall Rules

Check the current firewall status.

```bash
sudo ufw status
```

Display detailed firewall information.

```bash
sudo ufw status verbose
```

Display numbered firewall rules.

```bash
sudo ufw status numbered
```

### Step 5: Allow SSH Traffic on Port 22

Allow incoming SSH connections when remote SSH access is required.

```bash
sudo ufw allow 22/tcp
```

Verify the SSH rule.

```bash
sudo ufw status numbered
```

### Step 6: Block Incoming Traffic on Port 23

Port 23 is traditionally used by the Telnet protocol.

Create a firewall rule to block incoming TCP traffic on port 23.

```bash
sudo ufw deny 23/tcp
```

Verify the blocking rule.

```bash
sudo ufw status numbered
```

### Step 7: Enable the Firewall

Enable UFW to enforce the configured rules.

```bash
sudo ufw enable
```

Check the firewall status.

```bash
sudo ufw status verbose
```

Note: Check existing rules and default policies before enabling the firewall. Ensure that required remote access is permitted.

### Step 8: Test Firewall Connectivity

Use Netcat to check local port connectivity.

```bash
nc -vz 127.0.0.1 23
```

Review the connection result.

Note: A failed connection does not automatically prove that the firewall blocked the port. A listening service and an authorized test connection are required for a proper firewall test.

### Step 9: Remove the Temporary Blocking Rule

Remove the port 23 test rule after completing the practical.

```bash
sudo ufw delete deny 23/tcp
```

If UFW reports that the rule does not exist, check the current rules first.

```bash
sudo ufw status numbered
```

### Step 10: Final Firewall Verification

Verify the final firewall configuration.

```bash
sudo ufw status verbose
```

## 5. Important Firewall Commands

| Command | Description |
|---|---|
| `sudo apt update` | Updates package information |
| `sudo apt install ufw -y` | Installs UFW |
| `ufw version` | Checks UFW version |
| `sudo ufw status` | Displays firewall status |
| `sudo ufw allow 22/tcp` | Allows SSH traffic |
| `sudo ufw deny 23/tcp` | Blocks TCP port 23 |
| `sudo ufw enable` | Enables the firewall |
| `sudo ufw status numbered` | Lists firewall rules |
| `sudo ufw delete deny 23/tcp` | Removes the port 23 test rule |

## 6. How Does a Firewall Work?

A firewall monitors incoming and outgoing network traffic and filters connections according to predefined security rules.

- ALLOW: Permits matching network traffic.
- DENY: Blocks matching network traffic.
- INBOUND: Controls incoming connections.
- OUTBOUND: Controls outgoing connections.

### Firewall Working Process

Incoming Network Traffic  
↓  
UFW Firewall  
↓  
Checks Configured Security Rules  
↓  
Allows or Blocks Traffic

## 7. Vulnerability and Port Information

| Port | Protocol | Purpose |
|---|---|---|
| 22 | SSH | Secure remote administration |
| 23 | Telnet | Traditional remote terminal communication |

Blocking unnecessary ports helps reduce unauthorized network access.

## 8. Troubleshooting

### Problem 1: UFW Command Not Found

**Error:**

```text
sudo: ufw: command not found
```

**Solution:**

Install UFW using:

```bash
sudo apt update
sudo apt install ufw -y
```

### Problem 2: Could Not Delete Non-Existent Rule

**Error:**

```text
Could not delete non-existent rule
```

**Solution:**

Check existing rules:

```bash
sudo ufw status numbered
```

If the rule is already absent, no deletion is necessary.

### Problem 3: Firewall Is Inactive

**Solution:**

Enable UFW:

```bash
sudo ufw enable
```

Check the status:

```bash
sudo ufw status
```

### Problem 4: SSH Connection Problems

**Solution:**

If SSH access is required, allow TCP port 22:

```bash
sudo ufw allow 22/tcp
```

## 9. Current Project Status

- Kali Linux installed using Oracle VirtualBox.
- UFW package installation completed (after successful installation).
- Firewall configuration checked.
- Port 23 blocking rule configured when successfully applied.
- SSH port 22 allow rule configured when required.
- Firewall status verification performed.
- Connectivity testing performed.
- Temporary blocking rule checked for removal.
- Final firewall verification performed.

## 10. Learning Outcomes

- Learned basic firewall concepts.
- Understood UFW installation and configuration.
- Learned how to create firewall rules.
- Understood inbound and outbound traffic filtering.
- Learned how to allow SSH traffic.
- Practiced blocking unnecessary network ports.
- Learned firewall verification and troubleshooting.
- Understood the importance of network security.

 

## 11. Conclusion

This task provides practical knowledge of firewall installation, configuration, and management using UFW on Kali Linux. It demonstrates how to create rules to allow or block network traffic, test firewall configurations, and improve basic system security.

## 12. References

- https://www.kali.org/tools/ufw/
- https://help.ubuntu.com/community/UFW
- https://manpages.ubuntu.com/manpages/ufw.8.html
- https://www.kali.org/docs/

**Note:** Perform firewall configuration and network testing only on systems you own or are authorized to manage.
