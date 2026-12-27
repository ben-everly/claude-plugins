#!/usr/bin/env bash
# Builds a git repo in the current directory with history and a staged change.
set -eu
git init -q -b main .
git config user.name "Dev"; git config user.email "dev@example.com"
c(){ git add -A; git commit -q -m "$1"; }
mkdir -p packages/auth/src packages/billing/src
cat > packages/auth/src/reset.ts <<'TS'
import { randomBytes } from "crypto";

export function createResetToken(userId: string) {
  return { userId, token: randomBytes(32).toString("hex") };
}
TS
cat > packages/billing/src/invoice.ts <<'TS'
export const total = (lines: number[]) => lines.reduce((a, b) => a + b, 0);
TS
echo '{"private":true,"workspaces":["packages/*"]}' > package.json
c "chore: set up workspaces"
echo 'export const currency = "USD";' >> packages/billing/src/invoice.ts; c "feat(billing): add default currency"
echo '// tokens are hex' >> packages/auth/src/reset.ts; c "docs(auth): note token encoding"
cat > packages/auth/src/reset.ts <<'TS'
import { randomBytes } from "crypto";

const RESET_TOKEN_TTL_MS = 60 * 60 * 1000;

export function createResetToken(userId: string, now = Date.now()) {
  return {
    userId,
    token: randomBytes(32).toString("hex"),
    expiresAt: now + RESET_TOKEN_TTL_MS,
  };
}

export function isResetTokenValid(t: { expiresAt: number }, now = Date.now()) {
  return now < t.expiresAt;
}
// tokens are hex
TS
git add -A
