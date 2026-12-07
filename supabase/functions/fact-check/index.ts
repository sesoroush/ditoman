// Member-only retrieval of already-published fact checks, not a new verdict.
import { validateInput, normalizeReviews, readLimitedJson } from "./core.ts";
const origins=new Set(["https://ditoman.com","https://www.ditoman.com"]);
const cors=(origin:string)=>({"Access-Control-Allow-Origin":origin,"Access-Control-Allow-Headers":"authorization,apikey,content-type","Access-Control-Allow-Methods":"POST, OPTIONS","Vary":"Origin","Cache-Control":"no-store"});
const env=(key:string)=>Deno.env.get(key)||"";
Deno.serve(async req=>{
  const origin=req.headers.get("origin")||"";
  if(!origins.has(origin))return new Response(null,{status:403,headers:{"Cache-Control":"no-store"}});
  const headers=cors(origin);
  const json=(body:unknown,status=200)=>new Response(JSON.stringify(body),{status,headers:{...headers,"Content-Type":"application/json; charset=utf-8"}});
  if(req.method==="OPTIONS")return new Response(null,{status:204,headers});
  if(req.method!=="POST")return json({error:"method_not_allowed"},405);
  if(!req.headers.get("content-type")?.toLowerCase().startsWith("application/json"))return json({error:"invalid_content_type"},415);
  const token=req.headers.get("authorization")||"";
  if(!/^Bearer [A-Za-z0-9._-]{20,8192}$/.test(token))return json({error:"authentication_required"},401);
  const url=env("SUPABASE_URL"),anon=env("SUPABASE_ANON_KEY"),service=env("SUPABASE_SERVICE_ROLE_KEY"),google=env("GOOGLE_FACTCHECK_API_KEY");
  if(!url||!anon||!service||!google)return json({error:"service_unavailable"},503);
  try{
    const auth=await fetch(url+"/auth/v1/user",{headers:{apikey:anon,Authorization:token},signal:AbortSignal.timeout(6000)});
    if(!auth.ok)return json({error:"authentication_required"},401);
    const user=await auth.json();
    if(!user?.id||!user.email_confirmed_at)return json({error:"verified_email_required"},403);
    let parsed;
    try{parsed=await readLimitedJson(req);}catch{return json({error:"invalid_claim"},400);}
    const input=validateInput(parsed);
    if(!input)return json({error:"invalid_claim"},400);
    const reserve=await fetch(url+"/rest/v1/rpc/reserve_factcheck_attempt",{method:"POST",
      headers:{apikey:service,Authorization:"Bearer "+service,"Content-Type":"application/json"},
      body:JSON.stringify({p_user_id:user.id}),signal:AbortSignal.timeout(6000)});
    if(!reserve.ok)return json({error:"quota_unavailable"},503);
    const quota=await reserve.json();
    if(!quota?.allowed)return json({error:quota?.reason==="unverified"?"verified_email_required":"daily_limit_reached"},quota?.reason==="unverified"?403:429);
    const endpoint=new URL("https://factchecktools.googleapis.com/v1alpha1/claims:search");
    endpoint.searchParams.set("query",input.claim);
    endpoint.searchParams.set("languageCode",input.language);
    endpoint.searchParams.set("pageSize","10");
    // Key stays on the server and is not placed in the request URL.
    const found=await fetch(endpoint,{headers:{"X-Goog-Api-Key":google},signal:AbortSignal.timeout(10000)});
    if(!found.ok)return json({error:"provider_unavailable",remaining:quota.remaining},503);
    const matches=normalizeReviews(await found.json());
    // No claim text, account identifier or token is written to app logs or stored here.
    // The claim is sent to Google; explain this to members before activation.
    return json({status:matches.length?"search_matches":"no_match",verdict:null,matches,remaining:quota.remaining,
      checkedAt:new Date().toISOString(),method:"published_fact_checks_only"});
  }catch{
    return json({error:"service_unavailable"},503);
  }
});
