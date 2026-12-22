**User:** I want to add a `resolved` boolean column to the comments table, with
a migration, and have `revtool comments` print a ✓ next to resolved ones

**Assistant:** Looking at `store/schema.sql` and `cmd/comments.go`: comments
have `id`, `pr`, `author`, `body`, `created_at`, and `parent_id` for replies.
`revtool comments <pr>` lists them flat, oldest first. What's prompting it?

**User:** reviewers lose track of which comments they've already answered. jess
spent twenty minutes yesterday scrolling back through a long PR to find the ones
she still owed a reply

**Assistant:** What counts as answered for a reviewer?

**User:** they've replied under it. any reply from them under that comment

**Assistant:** Should answered comments be hidden, or still shown with a mark?

**User:** still shown, just marked
