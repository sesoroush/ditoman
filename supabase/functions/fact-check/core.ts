export type ClaimInput = { claim: string; language: "fa" | "en" };
export type Review = { claim: string; title: string; publisher: string; rating: string; date: string; url: string };
export function validateInput(value: unknown): ClaimInput | null {
  if (!value || typeof value !== "object") return null;
  const obj = value as Record<string, unknown>;
  if (typeof obj.claim !== "string" || (obj.language !== "fa" && obj.language !== "en")) return null;
  const claim = obj.claim.normalize("NFC").trim();
  const length = Array.from(claim).length;
  if (length < 10 || length > 500 || /[\u0000-\u0008\u000b\u000c\u000e-\u001f]/u.test(claim)) return null;
  return { claim, language: obj.language };
}
const txt = (x: unknown, n=500) => typeof x === "string" ? x.slice(0,n) : "";
const rec = (x: unknown): Record<string,unknown> => x && typeof x === "object" ? x as Record<string,unknown> : {};
export function normalizeReviews(raw: unknown): Review[] {
  const claims = rec(raw).claims;
  if (!Array.isArray(claims)) return [];
  const out: Review[] = [];
  const seen = new Set<string>();
  for (const item of claims.slice(0,10)) {
    const row = rec(item);
    const reviews = row.claimReview;
    if (!Array.isArray(reviews)) continue;
    for (const value of reviews.slice(0,5)) {
      const r=rec(value), p=rec(r.publisher);
      const url=txt(r.url,2048);
      try {
        const u=new URL(url);
        if(u.protocol!=="https:" || u.username || u.password || seen.has(u.href)) continue;
        seen.add(u.href);
        out.push({claim:txt(row.text),title:txt(r.title,300),publisher:txt(p.name || p.site,150),
          rating:txt(r.textualRating,150),date:txt(r.reviewDate,35),url:u.href});
      } catch { continue; }
      if(out.length>=5) return out;
    }
  }
  return out;
}
export async function readLimitedJson(req: Request,maxBytes=4096): Promise<unknown> {
  const length=Number(req.headers.get("content-length")||"0");
  if(length>maxBytes) throw new Error("too_large");
  const reader=req.body?.getReader();
  if(!reader) throw new Error("invalid_json");
  const chunks: Uint8Array[]=[];let total=0;
  try {
    while(true){
      const {value,done}=await reader.read();
      if(done)break;
      total+=value.byteLength;
      if(total>maxBytes){await reader.cancel();throw new Error("too_large");}
      chunks.push(value);
    }
  } finally {reader.releaseLock();}
  const all=new Uint8Array(total);let offset=0;
  for(const chunk of chunks){all.set(chunk,offset);offset+=chunk.length;}
  return JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(all));
}
