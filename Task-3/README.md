Cybersecurity Internship – Task 3

Vulnerability Assessment Using OpenVAS

1. Project Overview
The objective of this task is to install and configure OpenVAS (Greenbone Vulnerability Management) in Kali Linux and perform a vulnerability assessment on an authorized system.

2. Objective
- Understand vulnerability assessment.
- Install and configure OpenVAS.
- Learn about vulnerability scanning.
- Identify security weaknesses.
- Understand vulnerability severity levels.
- Generate and document scan reports.

3. Tools and Technologies Used
- Kali Linux
- Oracle VirtualBox
- OpenVAS / Greenbone Vulnerability Management (GVM)
- Firefox Browser
- Internet Connection

4. Installation Process
Step 1: Update Kali Linux

sudo apt update

Step 2: Install OpenVAS

sudo apt install gvm -y

Step 3: Configure OpenVAS

sudo gvm-setup

Step 4: Check Installation

sudo gvm-check-setup

Step 5: Synchronize SCAP Data

sudo greenbone-feed-sync --type scap

Step 6: Synchronize CERT Data

sudo greenbone-feed-sync --type cert

Step 7: Start OpenVAS

sudo gvm-start

5. Accessing the OpenVAS Dashboard
Open Firefox and enter:
https://127.0.0.1:9392

Login using:
- Username: admin
- Password: Generated during GVM setup (keep private).

6. Vulnerability Scanning Process
1. Open the Greenbone dashboard.
2. Check the feed synchronization status.
3. Select the authorized target system.
4. Configure a vulnerability scan.
5. Start the scan.
6. Wait for the scanning process to complete.
7. Review the vulnerability results.
8. Record findings and recommendations.

7. Vulnerability Severity Levels
Severity| Description
Critical| Very serious security issue
High| High-risk vulnerability
Medium| Moderate security issue
Low| Minor security issue
Log| Informational finding

8. Troubleshooting
Problem 1: Temporary Failure in Name Resolution
Solution: Check the internet connection and DNS configuration.

Problem 2: SCAP Data Missing
Command:
sudo greenbone-feed-sync --type scap

Problem 3: CERT Data Missing
Command:
sudo greenbone-feed-sync --type cert

Problem 4: Feed Update Lock
Wait for another feed synchronization process to finish. Do not manually delete the lock file.

9. Current Project Status
- Kali Linux installed using VirtualBox.
- GVM packages installed.
- GVM setup completed.
- OpenVAS scanner detected.
- Internet connectivity verified.
- SCAP data detected.
- CERT feed synchronization pending.
- Final installation verification pending.
- Vulnerability scan and report pending.

10. Learning Outcomes
- Learned vulnerability assessment concepts.
- Understood OpenVAS installation.
- Learned GVM configuration.
- Understood SCAP and CERT feeds.
- Learned basic vulnerability scanning procedures.
- Understood vulnerability severity levels.

11. Conclusion
This task provides practical knowledge of vulnerability assessment using OpenVAS in Kali Linux. It helps in understanding how to identify security weaknesses, analyze vulnerabilities, and improve system security.

12. References
- https://greenbone.github.io/docs/
- https://www.kali.org/tools/gvm/
- https://github.com/greenbone/greenbone-feed-sync

Note: Perform vulnerability assessments only on systems for which you have permission.
