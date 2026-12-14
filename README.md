
# OpsFlow AI

### Intelligent Business Operations & Procurement Automation

OpsFlow AI is an AI-assisted operations control tower designed to streamline inventory monitoring, procurement planning, supplier communication, and operational decision-making for FMCG businesses.

The project combines workflow automation, deterministic business rules, REST API integration, generative AI, and interactive business intelligence using a simulated ice cream manufacturing dataset.

## Business Problem

Manufacturing and FMCG businesses often rely on manual processes for:

- Monitoring raw material inventory
- Identifying potential stock shortages
- Calculating replenishment requirements
- Coordinating with suppliers
- Evaluating production feasibility
- Preparing operational reports

These repetitive processes create operational inefficiencies and increase the risk of delayed procurement and production disruptions.

OpsFlow AI demonstrates how these processes can be streamlined through automation and data-driven decision support.

## Project Preview

### Operations Dashboard

![Operations Dashboard](Screenshots/Dashboard.png)

### Procurement Queue

![Procurement Queue](Screenshots/procurement-queue.png)

## Key Features

### Inventory Intelligence

- Inventory position monitoring
- Dynamic reorder point calculations
- Safety stock management
- Supplier lead-time analysis
- Stock coverage analysis
- Urgent replenishment identification

### Procurement Automation

- Automated replenishment recommendations
- Supplier-specific purchase proposals
- Pack-size-adjusted order quantities
- Procurement priority classification
- Exportable procurement recommendations

### AI-Powered Supplier Communication

- Google Gemini API integration
- Context-aware supplier quotation drafts
- Request-for-quotation draft generation
- Structured procurement inputs
- Draft-only communication for human review

### Production Planning

- Raw material availability assessment
- Bill of materials-based calculations
- Production feasibility evaluation
- Material shortage identification

### Operations Dashboard

- Interactive Streamlit interface
- Executive KPI cards
- Supplier, material, and status filters
- Stock coverage and lead-time comparison
- Colour-coded inventory register
- Dedicated procurement queue
- Custom CSV upload and export

## Technology Stack

| Component | Technology |
|---|---|
| Workflow Automation | n8n |
| Artificial Intelligence | Google Gemini API |
| Business Logic | Python, JavaScript |
| Dashboard | Streamlit |
| Data Processing | Pandas |
| Integration | REST API, HTTP Requests |
| Data Storage | CSV, JSON |
| Testing | Python unittest |
| Containerization | Docker |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[Simulated Inventory Data] --> B[n8n Inventory Workflow]
    A --> C[Python Replenishment Engine]

    B --> D[Reorder Calculations]
    D --> E[Procurement Proposals]
    D --> F[Operations Summary]

    E -. Manual Transfer .-> G[Gemini API]
    G --> H[Supplier RFQ Draft]

    C --> I[Streamlit Dashboard]
    I --> J[Inventory Intelligence]
    I --> K[Procurement Queue]
    K --> L[CSV Export]

    M[Sample Production Data] --> N[Production Planning Workflow]
    N --> O[Material Feasibility Assessment]
```

## Automation Workflows

### 1. Inventory and Procurement Automation

Identifies inventory shortages, calculates reorder quantities, generates pending procurement proposals, and prepares an operational summary.

![Inventory Workflow](Screenshots/inventory-workflow.png)

### 2. Production Planning

Evaluates raw material availability against planned production requirements using an illustrative bill of materials.

![Production Workflow](Screenshots/production-workflow.png)

### 3. AI Supplier Communication

Uses structured procurement inputs and the Gemini API to generate supplier request-for-quotation drafts.

![AI Supplier Workflow](Screenshots/ai-supplier-workflow.png)

Supplier communication is draft-only. No external emails or purchase orders are automatically sent.

## Business Logic

### Inventory Position

```
Inventory Position = Current Stock + Incoming Stock
```

### Reorder Point

```
Reorder Point = Daily Usage × Supplier Lead Time + Safety Stock
```

A replenishment proposal is generated when inventory position is at or below the reorder point.

### Replenishment Quantity

```
Target Stock = Daily Usage × (Lead Time + 7) + Safety Stock

Required Quantity = Target Stock - Inventory Position
```

Recommended purchase quantities are rounded up to the supplier's pack size.

### Stock Coverage

```
Stock Coverage = Current Stock / Daily Usage
```

Materials requiring replenishment are classified as urgent when on-hand stock coverage is less than or equal to supplier lead time.

## Demonstration Results

The bundled synthetic FMCG dataset contains six raw materials across five suppliers.

| Operational Metric | Result |
|---|---:|
| Total Materials | 6 |
| Total Suppliers | 5 |
| Replenishment Candidates | 3 |
| Materials Not Requiring Replenishment | 3 |

### Recommended Procurement

| Material | Reorder Point | Inventory Position | Recommended Order |
|---|---:|---:|---:|
| Milk | 200 L | 120 L | 500 L |
| Cocoa | 26 kg | 15 kg | 40 kg |
| Cups | 900 pcs | 700 pcs | 1,600 pcs |

The system identifies three replenishment candidates and generates purchase recommendations based on consumption, lead time, safety stock, incoming inventory, and supplier pack sizes.

## Project Structure

```text
OpsFlow-AI/
├── data/
│   └── inventory.csv
├── workflows/
│   ├── inventory-procurement.json
│   ├── ai-supplier-draft.json
│   └── production-planning.json
├── tests/
│   └── test_engine.py
├── Screenshots/
│   ├── Dashboard.png
│   ├── procurement-queue.png
│   ├── inventory-workflow.png
│   ├── production-workflow.png
│   └── ai-supplier-workflow.png
├── app.py
├── engine.py
├── requirements.txt
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## Local Installation

### Prerequisites

- Python 3.11 or later
- Compatible Node.js and npm versions
- n8n Community Edition
- Gemini API key for optional AI integration
- Docker (optional)

### Dashboard Setup

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

Open the dashboard:

http://localhost:8501

### n8n Setup

Install n8n:

```bash
npm install -g n8n
```

Start the local instance:

```bash
n8n
```

Open the n8n editor:

http://localhost:5678

Alternatively, use the included Docker Compose configuration:

```bash
docker compose up -d
```

Import the workflow JSON files from the `workflows/` directory using the n8n editor's Import from File option.

Execute the workflows manually to explore their functionality.

### Gemini API Configuration

Create a Google Gemini API key through Google AI Studio.

Configure an HTTP Header Auth credential in n8n:

| Field | Value |
|---|---|
| Credential Type | Header Auth |
| Header Name | x-goog-api-key |
| Header Value | Your Gemini API key |

Select the configured credential in the Gemini draft node.

The configured model is `gemini-3.5-flash-lite`. Model availability and API quotas may vary by account.

Never commit API keys or credentials to the repository.

## Testing and Validation

Run the automated Python tests:

```bash
python -m unittest discover -s tests -v
```

### Test Results

| Test | Result |
|---|---|
| Incoming stock handling | Passed |
| Invalid inventory validation | Passed |
| Stock shortage calculation | Passed |

```text
test_incoming ... ok
test_invalid ... ok
test_shortage ... ok

Ran 3 tests

OK
```

All three Python unit tests passed during local validation.

The inventory procurement workflow was executed locally in n8n, and its replenishment results matched the Streamlit dashboard.

External API execution depends on valid credentials, model availability, and account quotas.

## Business Applications

The architecture can be adapted for:

- FMCG manufacturing
- Retail inventory management
- E-commerce operations
- Procurement management
- Supply chain decision support
- Business process automation
- Operational reporting

## Current Scope and Limitations

OpsFlow AI is a functional proof of concept using synthetic business data.

The dashboard and n8n workflows currently process separate inventory snapshots rather than a shared live database. Workflows are executed manually.

Supplier communication generates drafts only. Persistent purchase approvals, duplicate-order enforcement, live purchasing, and automated email delivery are not implemented.

Inventory calculations assume constant consumption, confirmed incoming stock, and no backorders.

Production feasibility does not account for manufacturing capacity, expiry, or cold-chain constraints.

No measured commercial savings or production deployment are claimed.

## Future Enhancements

- PostgreSQL or Supabase integration
- Scheduled inventory monitoring
- Persistent procurement approval workflows
- Supplier performance scorecards
- Demand forecasting
- Automated operational reporting
- Workflow retry mechanisms and audit logs
- Role-based access control
- Multi-warehouse inventory management

## Author

**Piyush Raj Singh**

Delhi Technological University (DTU)

Interests: Business Analytics, Product Analytics, AI Automation, and Business Operations.
