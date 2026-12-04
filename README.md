# Data Center Inventory & Cabling Validator

Demonstrates rack-unit collision detection, duplicate serial detection, cable endpoint validation, and port mapping from synthetic sample data.

```
python validate.py
python -m unittest discover -s tests -v
```

`inventory.json` is synthetic. Replace with anonymized authorized information only. Do not publish real customer rack maps or serial numbers.

Overview
Accurate infrastructure inventory data supports rack planning, hardware operations, cable tracing, asset management, and incident response. This project is a Python-based Data Center Inventory Management and Validation toolkit that demonstrates how common data-quality problems can be detected before records are trusted by technicians or infrastructure teams. All supplied asset records are synthetic lab data.
Core Validation
The validator checks sample inventory for overlapping rack-unit allocations that would represent physical placement conflicts. It also identifies duplicate device serial numbers and invalid cable endpoint references or missing port associations. These checks illustrate why consistency is important when documenting equipment across racks, ports, and interconnections. Findings are intended as review signals; real infrastructure changes still require technician verification.
Simulated API Integration
An additional mock integration test simulates retrieving JSON inventory records from an HTTP endpoint and feeding those records through the validation workflow. This allows the application to demonstrate the data ingestion and checking steps without using confidential enterprise inventories. The simulated API test was executed successfully, including cases involving duplicate assets, rack collisions, and invalid endpoints.
Test Coverage
The original local Python unit tests and sample inventory checks passed. The enhanced mock integration tests also passed in the test environment. These results verify the code against supplied examples, but not against live NetBox, ServiceNow, a production DCIM platform, or physical rack inventory. A production integration would require an approved service, documented schema, credentials, and additional testing.
Usage
Inspect the JSON sample records, run the validator and automated tests, and review the reported validation issues. Use known-good examples alongside deliberately incorrect records to understand what each rule catches. Avoid publishing actual asset inventories or device serial numbers from an employer.
Possible Enhancements
Future work could include read-only NetBox API synchronization, rack-elevation visualization, structured cable tracing, change-history records, and exception reporting. The present project should be presented as a simulated inventory-validation lab that demonstrates useful data-center operations concepts.
