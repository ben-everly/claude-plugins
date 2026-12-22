import { Router } from "express";
import { findUser } from "../db/users";

export const users = Router();

users.get("/users/:id", async (req, res) => {
  const user = await findUser(req.params.id);
  if (!user) return res.sendStatus(404);
  res.json(user);
});
