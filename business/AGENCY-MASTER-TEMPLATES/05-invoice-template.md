# INVOICE

**Invoice #:** {{INVOICE_NUMBER}}  
**Date:** {{INVOICE_DATE}}  
**Due date:** {{DUE_DATE}}

---

**From:**  
**Code & Scale**  
{{AGENCY_ADDRESS}}  
{{AGENCY_EMAIL}} | {{AGENCY_PHONE}}  
{{TAX_ID_LABEL}}: {{TAX_ID_NUMBER}}

**Bill to:**  
{{CLIENT_LEGAL_NAME}}  
{{CLIENT_CONTACT_NAME}}  
{{CLIENT_ADDRESS}}  
{{CLIENT_EMAIL}}

**Project:** {{PROJECT_NAME}}  
**SOW / Quote #:** {{REFERENCE_NUMBER}}

---

## Invoice details

| # | Description | Amount |
|---|-------------|--------|
| 1 | {{LINE_1_DESC}} | {{LINE_1_AMOUNT}} |
| 2 | {{LINE_2_DESC}} | {{LINE_2_AMOUNT}} |
| 3 | {{LINE_3_DESC}} | {{LINE_3_AMOUNT}} |

| | |
|---|---|
| **Subtotal** | {{SUBTOTAL}} |
| {{TAX_NAME}} ({{TAX_RATE}}%) | {{TAX_AMOUNT}} |
| **Total due** | **{{TOTAL_DUE}}** {{CURRENCY}} |

---

## Payment information

**Amount due:** **{{TOTAL_DUE}}** {{CURRENCY}}  
**Due date:** {{DUE_DATE}}

**Payment methods:**
- E-transfer: {{ETRANSFER_EMAIL}}
- Bank transfer: {{BANK_DETAILS}}
- Other: {{OTHER_PAYMENT}}

**Reference:** Invoice {{INVOICE_NUMBER}}

---

## Notes

{{INVOICE_NOTES}}

*Thank you for your business!*

---

**Payment status:** ☐ Unpaid  ☐ Partial  ☐ Paid  
**Paid on:** _______________  
**Amount received:** _______________
