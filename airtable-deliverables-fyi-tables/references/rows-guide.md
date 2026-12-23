# Adding rows to Deliverables and FYI

## Which table gets the row

| What Rachael shared | Table |
|---|---|
| A dashboard, app, interface, automation, or document made for the client | Deliverables |
| A how-to guide or reference sheet that teaches the client to use something | FYI |
| A training video made for the client | Both. Training videos are deliverables (Rachael, 2026-12-03). The file goes in FYI Attachments. The Deliverables row uses Type Training Video, Copy Held = Link only, and a Link to the FYI row (`https://airtable.com/<base>/<FYI table>/<FYI record>`) or the video's web address. Status is Draft until Rachael sends the video to the client. |

One row per thing the client can open. Several file formats of the same content share one row.

## Deliverables fields

| Field | How to fill it in |
|---|---|
| Name | What the client calls it. Keep Rachael's wording from her message ("Vendor letters Dashboard"). |
| Type | Dashboard, App, Training Video, Document, Automation or Other. |
| Status | Shared when Rachael has sent it to the client. Draft when it is not sent yet. In review, Approved and Superseded only when the client or Rachael says so. Never set Approved on your own: it tells the client's team the work is accepted. |
| Copy Held | File attached when the File field has a copy. Link only when the Link field is the only way to open it. |
| What It Is | 1 to 3 plain sentences on what it does and what it shows. Describe what is on the live page, not what it was meant to do. |
| Who It Is For | Names or roles at the client. |
| File | Attach when there is a copy. See "Files" below. |
| Link | The real web address. Find it in the live app (tab URLs such as `?tab=intake`), the base's interfaces or Rachael's message. Never build a link by guessing. If you cannot find one, ask Rachael and leave it blank until she answers. |
| Date Delivered | Today, when the message is one Rachael just sent or is sending (Rachael confirmed this on 2026-12-02). The date she gives otherwise. If neither, leave it blank and say so in Open Questions. |
| Delivered By | Rachael Quisel (XRAY), unless the message names someone else. |
| Client To-Do | The client's action from Rachael's message, word for word ("Please let me know in your sharing portal what stuff/data isn't showing up at all/correctly."). |
| Open Questions | Only real open questions. Empty it once the question is answered. |
| Supersedes | The name of the older deliverable this replaces. Also set the older row's Status to Superseded. |
| Last Checked | Only when someone opened it and confirmed it works. |
| Notes | Context worth keeping: a walkthrough planned, a sharing portal link, a caveat such as "this link opens the Zite editor, which needs a Zite sign-in". |

## FYI fields

| Field | How to fill it in |
|---|---|
| Title | What the client's team would search for ("Order Tracker training video"). |
| Summary | 2 or 3 sentences: what it covers and when to use it. |
| Document Text | The full text, so it can be searched: for a video, the narration script; for a document, its text. |
| Audience | Staff, Leadership or Both. |
| Topic | One of the base's existing Topic options. If none fits, use Other and tell Rachael, rather than adding an option. |
| Format | Training Video, How-To Document or Reference. |
| Source Link | The original's web address, if it lives outside Airtable. |
| Version / Updated | The date the guide was last changed. |
| Status | Draft until Rachael says she has reviewed it; then Final. |
| Attachments | The video, PDF or file. See "Files" below. |

## Files

- The Airtable connector attaches files by public URL. The personal-token connection's `upload_attachment` takes the whole file as base64 text, up to 5 MB, and that text passes through the conversation. That works for a small PDF. It does not work for a video.
- For any file over about 1 MB, or with no public URL, leave the attachment field empty and tell Rachael the exact file path to drag in. Write the same in the post-run document.
- Do not upload a client file to a public host to get a URL. That shares it.

## Updating rows that already exist

- Match on Name (Deliverables) or Title (FYI), ignoring case. Update the matching row instead of adding another.
- Before changing a value, record the old value in the Change Log row, so the change can be undone.
- When an answer arrives (a link, a date), fill the field in and empty the Open Questions text that asked for it.

## Worked example: Example Client, 2026-12-02

Rachael's message listed four dashboards: Vendor letters, Intake Window, Edit Records and Due Dates. It included a client to-do and a note that a walkthrough would happen on next week's call.

- 4 Deliverables rows: Type Dashboard, Status Shared, Copy Held Link only, the same Client To-Do on each, and the walkthrough note and sharing portal link in Notes.
- Links came from the live Zite app: `https://example.zite.so/`, `?tab=intake` and `?tab=due-dates`. The Edit Records link could not be found, so Rachael was asked. She gave the Zite editor URL and said she calls it Edit Records, though that's not exactly what it is. What It Is says so.
- Date Delivered was first left blank with an Open Question. Rachael then said "date delivered can be today", so it was set to 2026-12-02 and the Open Question was emptied.
- The training video got an FYI row (Status Draft, Document Text = the narration script). The 4.8 MB MP4 was left for Rachael to attach by hand.
- On 2026-12-03 Rachael decided training videos are deliverables, so the video also got a Deliverables row (`recXXXXXXXXXXXXXX`): Type Training Video, Status Draft because it was not sent to the client yet, Link to the FYI row.
- Each write got its own Change Log row.
