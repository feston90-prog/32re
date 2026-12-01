# Company presentation (PDF for sales emails)

Two versions, made from one source file (`presentation.html`):

| File | Photos | Status |
|---|---|---|
| `Prime-Solutions-Company-Presentation.pdf` (7 pages) | No client photos, drawings only | **Ready to send** |
| `Prime-Solutions-Company-Presentation-with-photos-PENDING-CLIENT-APPROVAL.pdf` (8 pages) | Client product photos + "Selected products" page | **Internal. Pending client approval, do not send yet** |

When the clients approve the photos, rename the second file (drop "PENDING-CLIENT-APPROVAL") and use it.

## Edit
1. Change the text in `presentation.html` (open it in a browser to preview; the switch at the top shows version A or B).
   Elements with class `only-a` appear only in the photo version, `only-b` only in the ready-to-send version.
2. Run `node build.js` (needs Node.js + Playwright) to rebuild both PDFs.
