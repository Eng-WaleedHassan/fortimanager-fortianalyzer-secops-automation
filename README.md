# FortiManager & FortiAnalyzer Enterprise SecOps Automation

Centralized Fortinet management and logging architecture using **FortiManager Multi-ADOM** policy governance, **JSON-RPC API Python automation** (bulk address object sync, install preview, revision verification), **Zero-Touch Provisioning (ZTP)** branch metadata variables, and **FortiAnalyzer Event Handlers & Executive SQL Reports**.

## Architecture Overview

![FortiManager & FortiAnalyzer Architecture](docs/images/architecture.png)

## Deployment Workflow

![FortiManager & FortiAnalyzer Deployment Flow](docs/images/deployment-flow.png)

## Repository Contents

| Path | Description |
|---|---|
| `automation/fmg_policy_sync.py` | Production FortiManager JSON-RPC API client supporting dry-run preview, bulk firewall address object creation from CSV, ADOM locking, and policy package install verification. |
| `samples/address_objects_sample.csv` | Sample enterprise address object CSV for automated FortiManager ingestion. |
| `fortianalyzer/executive-security-reports.sql` | Custom FortiAnalyzer SQL queries for Top Blocked Threats, Admin Config Changes, and High-Bandwidth Branch Consumption. |
| `fortianalyzer/event-handlers-baseline.json` | Exportable FortiAnalyzer Event Handler definitions for IPS critical attacks, Botnet C2 callbacks, and repeated admin login failures. |
| `templates/branch-ztp-cli-template.conf` | Standardized FortiManager CLI template using per-device metadata variables (`$(branch_id)`, `$(lan_subnet)`). |
| `runbooks/fmg-adom-change-management-sop.md` | Workflow Mode change approval, install preview inspection, and instant revision rollback SOP. |

## Real-World Enterprise Context (Saudi Arabia & Egypt)

Centralized multi-branch FortiGate governance across 15+ KSA/Egypt offices using FortiManager Multi-ADOM policy packages, Zero-Touch Provisioning (ZTP) CLI templates, JSON-RPC API bulk sync, and FortiAnalyzer SOC Event Handlers.

## Prerequisites & Target Environment

| Requirement | Specification |
|---|---|
| **Appliances** | FortiManager 7.2/7.4 + FortiAnalyzer 7.2/7.4 (VM or Hardware) |
| **API Access** | Dedicated FortiManager JSON-RPC API admin restricted to jump host IP |
| **Tooling** | Python 3.10+ (`requests`) for automated ADOM sync and compliance checks |
| **Ports** | TCP 541 (FGFM tunnel), TCP 514 (FAZ log upload), TCP 443 (JSON-RPC API) |

## Quick-Start Implementation Steps

1. **Clone & Review Parameters:**
   ```bash
   git clone https://github.com/Eng-WaleedHassan/fortimanager-fortianalyzer-secops-automation.git
   cd fortimanager-fortianalyzer-secops-automation
   ```
2. **Stage & Apply Network/Firewall Configurations:**
   Take a full configuration backup first, update site IPs/ASNs/PSKs in `templates/branch-ztp-cli-template.conf`, and apply during the Friday 02:00–05:00 maintenance window.
3. **Execute Python Tooling / Audits:**
   ```bash
   python3 automation/fmg_policy_sync.py
   ```
4. **Import Policies, Queries & Dashboards:**
   Import `fortianalyzer/event-handlers-baseline.json` into Microsoft Sentinel / Defender XDR / Entra ID / Intune / Grafana and validate in Report-Only / Audit mode before enforcement.

## Post-Deployment Verification Commands

```bash
diagnose dvm device list  # Confirm all managed FortiGates show In-Sync
execute fmupdate view-linkd-status && diagnose sql status sqlplugind
Confirm FortiAnalyzer Event Handlers trigger test alerts to SOC email/Teams
```

## Deployment Gotchas & Lessons Learned

- Always enable ADOM Workspace Mode when multiple engineers share FortiManager; review every line of Install Preview before pushing policy packages to HA perimeter clusters.

## KSA & Egypt Multi-Site Topology & IP Plan

![fortimanager-fortianalyzer-secops-automation Topology](docs/images/topology-and-matrix.png)

## Enterprise IP Addressing & VLAN Allocation Plan (KSA & Egypt)

| Site / Segment | Subnet / CIDR | VLAN | Purpose & Security Zone |
|---|---|---|---|
| **Riyadh HQ — Core Servers & AD** | `10.10.10.0/24` | VLAN 10 | Domain Controllers, AD CS PKI, DNS/DHCP, Management |
| **Riyadh HQ — ERP & App Tier** | `10.10.20.0/24` | VLAN 20 | SQL Always On, VMware vCenter, ERP/SharePoint/RDS |
| **Riyadh HQ — Backup & Storage** | `10.10.30.0/24` | VLAN 30 | Veeam v12 Hardened Linux Immutable Repo, iSCSI/vSAN |
| **Cairo Operations / DR Site** | `10.20.10.0/24` | VLAN 10 | Cairo Local DC, Branch File Sync, Secondary Firewall |
| **Regional Branches (Jeddah/Dammam/Alex)** | `10.30.0.0/16` | VLAN 40 | Branch Users, POS/Kiosk, Branch Switching & Wi-Fi |
| **Azure UAE North Hub & Spokes** | `10.100.0.0/16` | Cloud VNet | GatewaySubnet, Azure Firewall, Private Endpoints, AVD |
| **Isolated OT / Medical IoT / Quarantine** | `10.90.0.0/24` | VLAN 90/999 | Zero-Trust Isolated Zone (No Direct Internet Egress) |


## Notion Workspace Integration

Import the bundled `notion/` folder (`notion/Notion-Project-Hub.md` + `notion/implementation-tasks.csv`) directly into **Notion** (*Settings → Import → Markdown & CSV*) for an interactive project hub and task board.

## Author, Services & Direct Contact

**Waleed Abdel Wanis Hassan Hassanin** — *Senior IT Infrastructure & Systems Engineer | Founder of ServaSpace*  
12+ years of hands-on enterprise experience across **Saudi Arabia (Riyadh — Council of Cooperative Societies, 2015–2024; Al Sabiqat Technical Consultant, 2024–Present)** and **Egypt (Cairo — Independent Senior Consultant & Founder of ServaSpace)**.

- **Personal CV & Portfolio Website:** [https://waleedhassan.servaspace.com](https://waleedhassan.servaspace.com) *(Official ATS Executive CV & PDF)*
- **Enterprise IT & Cloud Services:** [https://servaspace.com](https://servaspace.com)
- **WhatsApp (Primary):** [+20 103 7777 823](https://wa.me/201037777823)
- **WhatsApp (Secondary):** [+20 155 44 82 882](https://wa.me/201554482882)
- **LinkedIn:** [https://www.linkedin.com/in/Eng-WaleedHassan](https://www.linkedin.com/in/Eng-WaleedHassan)
- **GitHub:** [https://github.com/Eng-WaleedHassan](https://github.com/Eng-WaleedHassan)
- **Email:** [eng.waleedhassan12@gmail.com](mailto:eng.waleedhassan12@gmail.com)
- **Certifications:** Fortinet NSE 4 FortiOS (2026) | Microsoft SC-300, AZ-104, MD-102 (2026) | Cisco CCNP Enterprise | MCSE (Cloud, Productivity, SharePoint, Server) | MCSA | Veeam & VMware Enterprise Specialist
