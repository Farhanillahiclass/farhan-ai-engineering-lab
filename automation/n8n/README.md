# n8n Automation Portfolio

<p align="center"><strong>17 selected workflows · JSON-derived architecture visuals · individual downloads</strong></p>

The workflow library includes a compact visual card for every selected automation and a detailed static architecture map on each workflow page. Visual maps are generated from exported node names and main-output connections; they do not certify live execution.

## Start here

<table>
<tr>
<td width="50%" valign="top">
<h3>Workflow library</h3>
<p>Browse 17 selected n8n workflows, each with its own JSON export, ZIP package and setup guide.</p>
<p><a href="./projects/README.md">Open workflow cards</a></p>
</td>
<td width="50%" valign="top">
<h3>Curated selection</h3>
<p>See selected versions, duplicate decisions and workflow scope.</p>
<p><a href="./portfolio/selected-workflows.md">Read selection notes</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>Release bundle</h3>
<p>Review sanitization and static validation notes for the workflow exports.</p>
<p><a href="./JSON-RELEASE-BUNDLE.md">Read release notes</a></p>
</td>
<td width="50%" valign="top">
<h3>Security &amp; reviews</h3>
<p>Inspect consolidated readiness notes, workflow-specific reviews and RSS hardening guidance.</p>
<p><a href="./audits/consolidated-backup-release-readiness.md">Audit</a> · <a href="./security/rss-lead-monitor-v6-hardening.md">RSS hardening</a></p>
</td>
</tr>
</table>

## Download and import

Every selected workflow folder contains a workflow JSON export and a dedicated README. Use the **Download Workflow JSON** button on the project page to download one workflow only. Then open [official n8n Cloud](https://app.n8n.cloud/register), create or sign in to a workspace, import the JSON, connect your own credentials and review all nodes before testing.

A downloaded JSON does not include private credentials and does not automatically activate a workflow. Use a separate test workspace and synthetic data.

## Evidence and testing policy

- A parsed JSON file or connected canvas is not proof of successful execution.
- A successful execution screenshot proves only the run shown.
- Never publish API keys, bot tokens, OAuth data, private chat IDs, personal email addresses, client sheet IDs, private webhook URLs, CVs, student records or CRM personal data.
- Use n8n Credentials and environment variables for secrets.
- Do not claim production readiness without a documented test plan and evidence for the relevant branches.

## Local validation

GitHub Actions are not required for this portfolio's current validation process. Use local JSON parsing and structural checks, then perform import and runtime tests in a separate n8n workspace.
