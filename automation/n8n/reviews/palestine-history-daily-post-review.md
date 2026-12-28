# Palestine History Daily Post — Static Workflow Review

## Authoritative source
- Archive: `palestine_latest.zip`
- Export: `New folder/Palestine History Daily Post.json`
- Nodes: **19** (18 functional nodes + 1 sticky note)
- Export metadata: `active: false`
- Review type: static JSON inspection; no n8n import or execution performed as part of this archive review.

This is the correct latest Palestine workflow source designated by the user. Do not replace it with the older Real photos variant from recovered_workflows.zip.

## Purpose and flow
The workflow selects the next topic from an n8n Data Table, sends it to a research/caption agent, uses Wikipedia search as a research tool, parses structured output and has a fallback caption agent/parser path. It then generates a post image, sends a personal preview through Telegram, provides a caption with a manual Instagram handoff button, marks the topic as posted, and sends image/caption messages to a Telegram channel. It also includes an email delivery path, a manual Post Now trigger and a schedule trigger.

## Node inventory
- Topic selection and state: Get Next Topic; Mark Topic As Posted.
- Research and writing: Research And Caption Agent; wikipedia_search; Post Parser; Caption Without Search Fallback; Fallback Post Parser; Final caption.
- Image generation and delivery: Generate Post Image (Free); Send Image To Me; Send Image To Channel.
- Preview and publishing messages: Send Caption To Me With Instagram Button; Send Caption To Channel; Email Post With Instagram Button.
- Triggers and model support: Post Now Button; Schedule Trigger; Google Gemini Chat Model; google gemini fallback.
- Documentation: one sticky note.

## Positive design points
- Separates topic selection, research, caption creation, parsing and delivery.
- Includes a fallback generation/parser route.
- Provides a personal preview step before channel delivery.
- Tracks posted topics in a Data Table.
- Supports both scheduled and manual initiation.

## Risks and required improvements
1. **Human editorial approval:** add an explicit approval gate before any public channel or email delivery.
2. **Historical accuracy:** distinguish established facts, interpretation and disputed claims. Require traceable source URLs for factual statements.
3. **Source quality:** Wikipedia is useful for discovery, but important claims should be checked against primary sources and reputable scholarship.
4. **Image rights:** retain image source, creator, license and attribution requirements. Verify the image-generation service's terms and the origin of any reference assets.
5. **Publishing controls:** restrict destination channel IDs, prevent duplicate posts and ensure the manual trigger cannot bypass approval.
6. **Credentials and destinations:** use n8n Credentials and environment variables; remove tokens, private chat IDs, email addresses and destination identifiers from public exports.
7. **Fallback behavior:** test invalid structured output, missing research, image generation failure and duplicate topic handling.
8. **Sensitive historical material:** use neutral, respectful wording and avoid unsupported or inflammatory claims.
9. **Email delivery:** verify recipients, formatting and approval controls before sending.
10. **Instagram handoff:** the Instagram-labelled button is a manual handoff; this export does not establish direct Instagram publishing.

## Version decision
Use only `palestine_latest.zip → New folder/Palestine History Daily Post.json` as the authoritative latest export. The recovered backup has a 19-node Hugging Face variant with similar node/type counts but different JSON content, and an 18-node Real photos variant. Do not silently substitute either older file.

## Portfolio decision
Strong candidate for a research-and-content-publishing case study after editorial, licensing, privacy and runtime controls are validated. Do not publish the raw export until credentials and destination settings are sanitized.

## Verification boundary
The latest archive metadata says `active: false`; this is only an export property. This static review does not prove successful execution, factual correctness, image licensing, or production readiness.
