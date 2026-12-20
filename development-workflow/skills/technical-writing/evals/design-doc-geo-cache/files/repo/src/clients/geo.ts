import { request } from "undici";

const BASE = "https://api.geoprovider.example/v2";

export async function geocode(
  address: string,
): Promise<{ lat: number; lng: number }> {
  const res = await request(
    `${BASE}/geocode?q=${encodeURIComponent(address)}`,
    {
      headers: { authorization: `Bearer ${process.env.GEO_API_KEY}` },
    },
  );
  if (res.statusCode === 429) {
    throw new Error("geo provider rate limit");
  }
  const body = (await res.body.json()) as { lat: number; lng: number };
  return body;
}
