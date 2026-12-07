import { validateInput, normalizeReviews, readLimitedJson } from "./core.ts";
function assert(value:unknown){if(!value)throw new Error("assertion failed");}
Deno.test("validate unicode bounds, supported languages and non-object input",()=>{
  assert(validateInput({claim:"این یک ادعای قابل بررسی است",language:"fa"}));
  assert(validateInput({claim:"😀".repeat(500),language:"en"}));
  assert(!validateInput({claim:"😀".repeat(501),language:"en"}));
  assert(!validateInput({claim:"short",language:"en"}));
  assert(!validateInput({claim:"A legitimate-looking sentence",language:"xx"}));
  assert(!validateInput(null));
  assert(!validateInput({claim:"A bad \u0000 character",language:"en"}));
});
Deno.test("reviews retain attribution and reject unsafe or duplicate links",()=>{
  const results=normalizeReviews({claims:[{text:"A claim",claimReview:[
    {url:"javascript:alert(1)",textualRating:"True"},
    {url:"https://user:pass@example.org/story"},
    {url:"https://example.org/review",publisher:{name:"Publisher"},textualRating:"Misleading"},
    {url:"https://example.org/review",textualRating:"False"}]}]});
  assert(results.length===1&&results[0].publisher==="Publisher"&&results[0].rating==="Misleading");
});
Deno.test("no provider results means no matches, not false",()=>{assert(normalizeReviews({}).length===0);});
Deno.test("body size is bounded",async()=>{
  let refused=false;
  try{await readLimitedJson(new Request("https://example.org",{method:"POST",body:"x".repeat(4100)}));}
  catch{refused=true;}
  assert(refused);
  assert((await readLimitedJson(new Request("https://example.org",{method:"POST",body:'{"x":1}'})) as {x:number}).x===1);
});
