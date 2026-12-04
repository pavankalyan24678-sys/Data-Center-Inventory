# Data Center Inventory & Cabling Validator

Demonstrates rack-unit collision detection, duplicate serial detection, cable endpoint validation, and port mapping from synthetic sample data.

```
python validate.py
python -m unittest discover -s tests -v
```

`inventory.json` is synthetic. Replace with anonymized authorized information only. Do not publish real customer rack maps or serial numbers.

# Data Center Inventory Management & Validation
Accurate infrastructure inventory data plays a critical role in data center operations, including rack planning, hardware maintenance, cable tracing, asset management, and incident response. This project is a Python-based Data Center Inventory Management and Validation toolkit designed to identify common inventory inconsistencies and improve infrastructure documentation accuracy. The application uses synthetic laboratory data to demonstrate how automated validation can help Data Center Technicians, Network Engineers, and Infrastructure Operations teams maintain reliable equipment records.

The project focuses on detecting overlapping rack-unit allocations, duplicate device serial numbers, invalid cable endpoint references, and missing network port associations. These validation checks help identify potential physical equipment conflicts, inventory discrepancies, and cabling documentation errors. By automating these checks using Python, the toolkit demonstrates how infrastructure teams can reduce manual review effort, improve data consistency, and identify issues before relying on inventory records for operational decisions.

The project also includes simulated API integration testing, demonstrating how JSON-based inventory records can be retrieved from a mock HTTP endpoint and processed through the validation workflow. This approach allows the application to demonstrate external data ingestion without accessing confidential enterprise systems. The simulated integration tests successfully identified duplicate assets, rack allocation conflicts, and invalid cable endpoints.

Testing included Python unit tests, sample inventory validation, and simulated HTTP API integration checks. All included automated tests passed in the test environment. However, these results do not represent validation against live NetBox, ServiceNow, production Data Center Infrastructure Management (DCIM) platforms, or physical data center equipment.

The application provides a practical foundation for understanding infrastructure inventory management, automated validation, and data center operational workflows. Future enhancements could include read-only NetBox API integration, rack-elevation visualization, automated cable tracing, change-history tracking, and detailed exception reporting. Overall, this project demonstrates practical Python automation, structured data processing, API testing, and infrastructure documentation concepts relevant to modern Data Center Operations and Network Engineering environments.
