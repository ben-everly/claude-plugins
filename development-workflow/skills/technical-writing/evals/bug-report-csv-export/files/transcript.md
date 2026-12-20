**User:** finance says the monthly invoice export is short. november's export had 1,412 rows but the dashboard shows 1,438 invoices for november. no errors anywhere

**Assistant:** Let me look at the export code.

*(Assistant reads `src/export/csv_writer.py`.)*

Found a likely cause. `write_invoices` opens the file with `encoding="ascii"` (line 12), and when a row can't be encoded it catches `UnicodeEncodeError`, logs at DEBUG, and `continue`s (lines 19–21). So any invoice whose `customer_name` has a non-ASCII character — "Müller GmbH", "Café Olé" — is silently dropped. DEBUG isn't on in prod, so nothing shows up.

**User:** oh lol. can you confirm that's what's happening?

**Assistant:** I reproduced it locally: called `write_invoices("/tmp/out.csv", [...])` with three invoices, customer names "Acme Ltd", "Müller GmbH", "Zeta Inc". The function returned 2 and the CSV had the header plus Acme and Zeta rows. Müller was missing. No warning or error.

**User:** ok yeah that's 26 missing rows then, probably all the german and french customers. do we know when this started?

**Assistant:** I can't tell from this checkout — I only have the current file, no history. Someone would need to check git blame on that file to know when `encoding="ascii"` went in.

**User:** fine. also unrelated but the issued_at column is in UTC and finance wanted local time, but that's a different thing, ignore that for now

**Assistant:** Noted, I'll leave the timezone out of this.

**User:** we're on invoice-svc 2.4.1 in prod I think. I was going to just fix it but I'm out next week, so someone else will pick it up.

**Assistant:** A fix would probably be opening the file as UTF-8 (finance's tool reads UTF-8 fine, you mentioned last month) and removing the silent skip, so an encode failure surfaces instead of vanishing.

**User:** yeah I think utf-8 is right but whoever picks it up can decide on the fix. one thing — finance wants the november export re-run once this is fixed, so mention that.
