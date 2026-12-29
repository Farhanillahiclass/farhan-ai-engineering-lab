# AI Sales Outreach Agent — Make.com Blueprint

This package documents a Make.com sales-support automation scenario. It is a no-code workflow blueprint, not a Python application.

## Workflow overview

The scenario is designed to:

1. Watch Gmail for new unread sales inquiries.
2. Extract sender and company context for research.
3. Use Make AI web research and an AI agent to prepare lead information.
4. Qualify leads into high, medium, or low priority using budget and intent signals.
5. Check Google Calendar availability and prepare proposed meeting windows.
6. Create a tailored email as a Gmail draft.
7. Notify the team through Slack.

**Human review is required:** the generated email remains a Gmail draft. A person must review and send it; the scenario should not be described as autonomously sending outreach emails.

## Platform and integrations

- Make.com scenario automation
- Gmail
- Make AI Agent / AI web search
- Google Calendar
- Slack

The exact AI model and available modules depend on the Make account and connections selected during setup.

## Import and configure

1. Sign in to your Make.com account.
2. Import the included Make.com blueprint JSON file into a new scenario, or use the published shared template:
   [Sales Outreach Agent template](https://eu1.make.com/public/shared-scenario/Yc4hBGX2pB4/sales-outreach-agent).
3. Reconnect each required service. Connections and credentials are not included in the blueprint.
4. Review the Gmail trigger, AI prompts, company research fields, qualification rules, Calendar settings, Gmail draft creation, and Slack destination.
5. Test with synthetic lead messages and a test calendar.
6. Enable the scenario only after checking permissions, outputs, and error handling.

## Important operating notes

- A public template does not grant access to another person's Gmail, Calendar, Slack, or Make account.
- Re-authorize integrations in your own account; never place API keys or OAuth tokens in the exported blueprint or public repository.
- AI research and lead qualification can be incomplete or inaccurate. Review generated company information and priority labels.
- Calendar availability can change before a proposed meeting is accepted.
- Review the generated HTML email before sending it.
- Apply consent, suppression, privacy, and email-compliance requirements before using the workflow with real contacts.

## Package scope

This repository package is a portable workflow/template reference. It does not include a live connected Make account, active credentials, or proof that integrations are currently executing. Test the imported scenario in your own workspace.

## License

See the included `license` file (lowercase filename).
