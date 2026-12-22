**User:** the nightly CRM sync duplicated some contacts again. I saw it in the
Dec 3 run and the Dec 17 run, could be other nights too, nobody checks. the dups
have the same email but different contact ids.

**Assistant:** Do you know what triggers it? Anything unusual in those runs?

**User:** no idea what triggers it. I re-ran the sync by hand like ten times
yesterday and never got a dup. the only odd thing in the Dec 17 log is this:

```
2026-12-17T02:14:09Z WARN sync: upstream page 14 timeout, retrying (attempt 2/3)
```

could be related, could be nothing. Dec 3's logs already rotated out.

**Assistant:** When the sync meets a contact whose email already exists, what
should it do: skip it, merge into the existing one, or fail the run?

**User:** honestly no idea, that's a product call. Priya owns the CRM rules, she
would know.
