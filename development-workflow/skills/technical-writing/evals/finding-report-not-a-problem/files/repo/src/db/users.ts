import { pool } from "./pool";

export async function findUser(id: string) {
  const { rows } = await pool.query(
    "SELECT id, email FROM users WHERE id = $1",
    [id],
  );
  return rows[0] ?? null;
}
