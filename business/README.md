# Code & Scale — Business Document Pack

Professional templates for client projects, billing, and internal operations.

## Folder structure

```
business/
├── README.md                          ← You are here
├── AGENCY-MASTER-TEMPLATES/           ← Blank templates (copy for each new client)
├── clients/
│   └── CLIENT — Bella Beauty Salon/   ← Example filled client pack
└── internal/                          ← Founders & agency operations
```

## How to use

1. **New client** — Copy `clients/_CLIENT-TEMPLATE/` (or duplicate Bella folder) and rename to `CLIENT — [Business Name]`.
2. **Fill placeholders** — Search for `{{LIKE_THIS}}` and replace with real details.
3. **Numbering** — Keep the `01`, `02`… prefix so files stay in workflow order.
4. **Export to Word/PDF** — Open any `.md` file in Word, Google Docs, or use [Pandoc](https://pandoc.org/):  
   `pandoc file.md -o file.docx`
5. **Sign** — Use PDF for final signed versions; store signed copies in the client folder.

## Recommended workflow per project

| Step | Document | When |
|------|----------|------|
| 1 | Client Intake Form | First contact |
| 2 | NDA (if needed) | Before sharing sensitive info |
| 3 | Quote / Proposal | After discovery call |
| 4 | Master Service Agreement | Before deposit |
| 5 | Statement of Work | Attached to MSA |
| 6 | Invoice (deposit) | On contract signing |
| 7 | Change Orders | Any scope change |
| 8 | Invoice (milestones) | Per payment schedule |
| 9 | Project Handoff | At launch |
| 10 | Maintenance Agreement | Optional ongoing |

## Founders

- **Imane Ouahid** — Web & Visual Design / Development  
- **Sara Lachkar** — Marketing & Client Relations  

Update contact details in templates before sending to clients.

## Converting to .docx / PDF

**Pre-built branded files** (logo + Code & Scale header/footer):

```
business/docx/   ← Word documents (ready to send)
business/pdf/    ← PDF versions
```

### Regenerate after editing templates

```bash
python business/scripts/generate-docx.py
python business/scripts/generate-pdf.py
```

### Manual conversion (alternative)

- **Word:** Open any `.md` file → Save As `.docx`
- **Google Docs:** Upload `.md` or paste content → Download as Word/PDF

## Legal note

These templates are starting points, not legal advice. Have a lawyer review before use in Quebec/Canada.
