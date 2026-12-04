---
name: reply-to-review
description:
  Use when review feedback has been addressed and the review needs replies.
---

# Reply to Review

1. **Check the branch is pushed.** Replies cite commits the reviewer must be
   able to open. If tracked changes are uncommitted or commits are unpushed,
   tell the user to push first, and stop.
2. **Collect the addressed issues** from this conversation, with what was
   decided for each: the fixing commits, or why it was left alone. With no issue
   list yet, invoke `gather-review-issues`. If an outcome is unclear, ask. Take
   each fix's SHA from the pushed history, not from earlier in the conversation:
   pushing can squash fixups and change SHAs.
3. **Group by reply target**: the review thread or comment a reply can be posted
   to. Chat issues have none; skip them. Issues sharing a `link` share a target
   and get one reply, one entry per issue. If you can't tell where a reply would
   go, ask.
4. **Draft every reply**, short and factual, no thanks or praise. Use the
   sentence that fits, or both for a partly fixed issue:

   ```text
   Fixed in <short SHA>. <One-sentence description of the change.>
   Decided not to fix because <reason>.
   ```

   Name every fixing commit. A shared target's reply is a list, each entry led
   by the point it answers.

5. **Decide each reply.** Show all drafts at once, under their issue numbers and
   targets, then one `AskUserQuestion` per draft: **Reply + resolve**, **Reply
   only**, **Resolve only**, **Skip**. Offer the resolve options only where the
   target can be resolved. If the user edits a draft, settle it and re-ask. Post
   nothing until every draft has a decision.
6. **Post.** Reply to inline comments in their threads, others as a top-level
   comment on the review. Report what was posted and resolved, with links.
