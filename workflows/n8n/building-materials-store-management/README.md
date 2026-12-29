<p align="center"><a href="./building-materials-store-management.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download building-materials-store-management workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/building-materials-store-management/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# Building Materials Store Management

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Building Material store Management workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Inventory, orders, stock updates, restock handling, invoices, notifications and audit/error paths.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/building-materials-store-management/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/building-materials-store-management/building-materials-store-management.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Inventory, orders, stock updates, restock handling, invoices, notifications and audit/error paths.

- **Source:** reviewed n8n backup archive
- **Nodes:** 42
- Release: sanitized workflow JSON and ZIP package are available for review. Configure your own credentials before testing.

## Setup
1. Use a separate n8n test workspace.
2. Import the published workflow.json into a separate n8n test workspace.
3. Reconnect credentials inside n8n and replace account-specific IDs with your own test values.
4. Use synthetic data; check success and failure branches before activation.

## Project notes
Main workflow selected; 2-node material sub-workflow is supporting only.

Static review is not runtime certification. No production-readiness claim is made.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 42, including 5 sticky notes |
| Activation state | Inactive (`active: false`) |
| Entry points | Order webhook, inventory form, restock webhook and execute-workflow trigger |
| Storage/integrations | Google Sheets, Gmail, Green API HTTP requests and internal workflow execution |
| Error path | Error Trigger, admin email and error-log sheet |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

The order webhook parses a cart, checks stock, builds the cart result and branches according to order success. Successful lines are split, stock is deducted, the order is recorded, and confirmation/invoice messages are prepared. Failure paths produce failure notifications. Inventory form input is normalized and upserted; a separate restock workflow checks inventory, evaluates low stock, updates stock, writes audit rows and notifies the manager. The error workflow formats failures and sends an admin alert while recording an error log.

### Configuration and safety review

Verify webhook authentication, order idempotency, stock concurrency, partial-order behaviour, inventory row keys, currency/quantity validation, invoice totals and duplicate webhook handling. Reconnect Sheets/Gmail and configure Green API endpoints and credentials. Confirm the two-workflow restock handoff and expected input/output fields. Test successful orders, insufficient stock, unknown products, repeated webhooks, failed message delivery and error logging using synthetic inventory. Do not connect this export to a real store until reconciliation and rollback behaviour are verified.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Sheets-27364b?style=for-the-badge&logo=googlesheets&logoColor=white" alt="Google Sheets"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/WhatsApp-27364b?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Error_Trigger-FF6D5A?style=flat-square" alt="Error Trigger"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-Gmail-FF6D5A?style=flat-square" alt="Gmail"> <img src="https://img.shields.io/badge/n8n_node-Google_Sheets-FF6D5A?style=flat-square" alt="Google Sheets"> <img src="https://img.shields.io/badge/n8n_node-Webhook-FF6D5A?style=flat-square" alt="Webhook"> <img src="https://img.shields.io/badge/n8n_node-Execute_Workflow-FF6D5A?style=flat-square" alt="Execute Workflow"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Form-FF6D5A?style=flat-square" alt="Form"> <img src="https://img.shields.io/badge/n8n_node-Execute_Workflow_Trigger-FF6D5A?style=flat-square" alt="Execute Workflow Trigger"> <img src="https://img.shields.io/badge/n8n_node-Form_Trigger-FF6D5A?style=flat-square" alt="Form Trigger">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)