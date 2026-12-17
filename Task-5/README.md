# Task 5: Capture and Analyze Network Traffic Using Wireshark

## 1. Overview

This project focuses on capturing and analyzing live network traffic using Wireshark. Wireshark is a free and open-source network protocol analyzer used to inspect network packets and understand communication between devices.

## 2. Objective

- Capture live network packets.
- Understand how network protocols work.
- Identify different protocols such as DNS, TCP, HTTP, TLS and ICMP.
- Apply display filters in Wireshark.
- Analyze packet information.
- Export captured network traffic into a `.pcap` file.

## 3. Tools and Technologies Used

- **Wireshark:** Network packet analyzer.
- **Operating System:** Windows / Kali Linux.
- **Web Browser:** Google Chrome.
- **Command Prompt:** To generate network traffic using ping.

## 4. Implementation Steps

### Step 1: Install Wireshark

1. Visit https://www.wireshark.org/download.html.
2. Download the appropriate installer.
3. Install Wireshark and Npcap.
4. Open the Wireshark application.

### Step 2: Select Network Interface

1. Open Wireshark.
2. Identify the active network interface.
3. Select Wi-Fi or Ethernet.
4. Double-click the interface to start capturing packets.

### Step 3: Generate Network Traffic

1. Open Google Chrome.
2. Visit websites such as Google and Wikipedia.
3. Open Command Prompt.
4. Execute the following command:

```bash
ping google.com
```

5. Observe the generated network traffic in Wireshark.

### Step 4: Stop Packet Capture

1. Allow packet capturing for approximately one minute.
2. Click the red Stop button.
3. Observe the captured packets.

### Step 5: Apply Protocol Filters

Use the following display filters:

| Protocol | Filter | Purpose |
|---|---|---|
| DNS | `dns` | Domain name resolution |
| TCP | `tcp` | Reliable communication |
| HTTP | `http` | Web communication |
| TLS | `tls` | Encrypted communication |
| ICMP | `icmp` | Network diagnostics |
| UDP | `udp` | Connectionless communication |

### Step 6: Identify Network Protocols

Identify at least three protocols from the captured traffic.

**DNS:** Converts domain names into IP addresses.

**TCP:** Provides reliable data transmission between devices.

**ICMP:** Used for network diagnostics and ping operations.

**TLS:** Provides encryption for network communication.

### Step 7: Export Capture File

1. Click File.
2. Select Save As.
3. Choose the destination folder.
4. Enter the filename:

`Task5_Network_Traffic.pcap`

5. Select the `.pcap` format.
6. Click Save.

### Step 8: Analyze Packet Details

Examine the following packet information:

- Source IP address.
- Destination IP address.
- Protocol type.
- Packet length.
- Source port.
- Destination port.

## 5. Protocols Identified

| Protocol | Description |
|---|---|
| DNS | Resolves domain names into IP addresses. |
| TCP | Provides reliable communication. |
| ICMP | Supports network diagnostics. |
| TLS | Secures network communication. |
| UDP | Provides connectionless communication. |

*Only include protocols actually observed in your capture.*

## 6. Screenshots

Add your actual screenshots in this section:

1. Wireshark installation.
2. Network interface selection.
3. Live packet capturing.
4. DNS protocol filtering.
5. TCP protocol filtering.
6. Packet details analysis.
7. Saved PCAP file.

## 7. Deliverables

- Network traffic capture file (`.pcap`).
- Wireshark screenshots.
- Protocol identification report.
- Packet analysis observations.

## 8. Result

Successfully captured live network traffic using Wireshark and identified different network protocols using display filters.

## 9. Conclusion

This task provided practical knowledge of network traffic capturing and packet analysis. Wireshark helped identify different network protocols and examine packet information, including source IP addresses, destination IP addresses and packet lengths. The captured traffic was exported into a PCAP file for further analysis.

## 10. Learning Outcomes

- Understanding network packet capturing.
- Learning basic network protocols.
- Using Wireshark display filters.
- Analyzing network communication.
- Developing practical network security skills.

 
