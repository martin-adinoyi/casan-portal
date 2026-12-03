# CASAN Portal: Project Brief (read this first)

Project: CASAN Lokoja Diocese Portal (Catholic Altar Servers Association of Nigeria). Four deaneries: Okene, Lokoja, Kabba, Isunlu. Only Okene is live; the others show "site not available for now". Current build: the Okene ID card portal.

Stack: FastAPI + Jinja templates, HTML/CSS, ONE small JavaScript file (static/preview.js) for the live preview. Everything else is Python: gspread (Google Sheets), google-api-python-client (Drive), OpenCV + Pillow (photo check, card drawing), qrcode, FastAPI session/auth tools, uvicorn. Hosting: Render or PythonAnywhere free tier. Photos never stay on the server disk (it may be wiped): they go to Google Drive.

People: altar server (public form), executive (admin dashboard), Chaplain (admin dashboard), parish priest (one-time approval link, no account).

Flow and statuses: Pending -> Executive verified -> Priest approved -> Issued. Rejected is possible at the executive and priest steps. The executive checks the passport photo, the parish and the claimed post BEFORE the priest approves. The ID number is created only when the priest approves; then the status becomes Issued and issued_date is set.

ID number: deanery code + year + 3-digit running number + parish code, e.g. COD2026001JNG. Deanery code comes from config.py (Okene = COD). Running number counts issued cards. Parish codes in config.py are final: do not change them.

Card front (landscape, 85.6 x 54 mm assumed): CASAN logo (left) and St. John Berchmans icon (right) in the header; association, diocese, deanery name, "Identity Card"; passport photo; Name; Parish (short name); Post (a parish post or a deanery post, e.g. Member); Year joined; Issued date; ID number; holder's signature line. NO date of birth.
Card back: QR code to the verification page, ownership line, site link, email, one contact phone, Chaplain's name and signature image.

Photo: JPG or PNG only; exactly one face, looking straight at the camera, centred; crop to 35:45; resize small.

Google Sheet columns: submitted_at, full_name, parish_code, parish, post, year_joined, server_phone, priest_name, priest_phone, photo_link, status, executive_note, verified_by, approved_at, id_number, issued_date.

Design: mobile first (360px wide). Red main colour, white base, gold accent, dark text, all as CSS variables. Simple UI. Plain-English messages.

Privacy: never commit real data or secrets. The public verification page shows only name, parish, post, year joined, ID number and status. Never phone numbers.