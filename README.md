# Automated DISA STIG Compliance & Remediation Engine (ICS/OT)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![NIST Framework](https://img.shields.io/badge/NIST-SP%20800--53%20%7C%20SP%20800--82-blue)](https://csrc.nist.gov/)
[![DoD Standard](https://img.shields.io/badge/DoD-DISA%20STIG-green)](https://public.cyber.mil/stigs/)

An enterprise-grade python utility designed to automate cybersecurity auditing, safe remediation, and RMF artifact creation for Industrial Control Systems (ICS) and Operational Technology (OT) environments.

Developed specifically to support mission-critical defense infrastructure—such as maritime vessel control systems and shore-side operational assets—where **Safety and Availability take priority over Confidentiality**.

---

## Key Capabilities

* **XCCDF/SCAP Benchmark Parsing:** Automatically ingests and extracts vulnerability data, severity levels, and NIST control mappings from DISA STIG XML benchmarks.
* **ICS-Safe Conditional Remediation Engine:** Applies configurations conditionally with built-in dry-run checks to prevent unauthorized service disruptions or unexpected downtime on critical Programmable Logic Controllers (PLCs) or Human-Machine Interfaces (HMIs).
* **Automated RMF / eMASS Reporting:** Generates structured, exportable CSV reports pre-mapped to **NIST SP 800-53 Rev 5** controls for instant inclusion into **Plan of Action and Milestones (POA&M)** documentation.

---

## Standards & Compliance Frameworks Mapped

| Standard / Instruction | Focus Area |
| :--- | :--- |
| **NIST SP 800-53 Rev 5** | Security and Privacy Controls for Information Systems (AC, CM, IA, SI families) |
| **NIST SP 800-82 Rev 3** | Guide to Operational Technology (OT) Security |
| **DoDI 8510.01** | Risk Management Framework (RMF) for DoD Information Technology |
| **DISA STIGs** | Defense Information Systems Agency Security Technical Implementation Guides |

---

## Quick Start

### 1. Requirements
* Python 3.8+
* `pip install -r requirements.txt`

### 2. Basic Usage
Run an audit against a sample STIG file and export the eMASS-ready POA&M report:

```bash
python main.py -f samples/sample_stig.xml -o poam_export.csv