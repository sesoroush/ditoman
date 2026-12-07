/* Beta UI: no credentials or user input are collected while disabled. Session token is in memory only. */
(function(){
"use strict";
const cfg=window.DITOMAN_MEMBER_CONFIG,mount=document.getElementById("ditoman-member-beta");
if(!mount||!cfg?.enabled||!cfg.anonKey||!cfg.turnstileSiteKey||!/^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(cfg.supabaseUrl))return;
const en=document.documentElement.lang==="en",t=(fa,eng)=>en?eng:fa,lang=en?"en":"fa";
const el=(tag,text,parent=mount)=>{const a=document.createElement(tag);if(text)a.textContent=text;parent.append(a);return a;};
const button=(text,parent=mount)=>{const b=el("button",text,parent);b.type="button";return b;};
const label=(txt,field,parent)=>{const l=el("label",txt,parent);l.htmlFor=field.id;};
let accessToken="",emailValue="",captcha="",widget=null,attemptBusy=false;
const status=el("p","",mount);status.className="dm-member-status";status.setAttribute("role","status");status.setAttribute("aria-live","polite");
const show=x=>{status.textContent=x;};
const sign=el("section","",mount);el("h2",t("ورود یا عضویت با ایمیل","Sign in or join by email"),sign);
el("p",t("ایمیل برای ایجاد و حفاظت حساب استفاده می‌شود. خبرنامه کاملاً اختیاری است. ارسال پیام تبلیغاتی نیازمند انتخاب جداگانه است.","Email is used to create and protect your account. Newsletters are optional and require a separate choice."),sign);
const email=el("input","",sign);email.id="dm-member-email";email.type="email";email.autocomplete="email";email.maxLength=254;
label(t("ایمیل","Email"),email,sign);sign.insertBefore(sign.lastChild,email);
const cap=el("div","",sign);
const send=button(t("ارسال کد یک‌بارمصرف","Send one-time code"),sign);send.disabled=true;
const verifyBox=el("div","",sign);verifyBox.hidden=true;
const code=el("input","",verifyBox);code.id="dm-member-code";code.inputMode="numeric";code.autocomplete="one-time-code";code.maxLength=12;
label(t("کد ایمیل‌شده","Code from your email"),code,verifyBox);verifyBox.insertBefore(verifyBox.lastChild,code);
const verify=button(t("تأیید کد","Verify code"),verifyBox);
const member=el("section","",mount);member.hidden=true;
el("h2",t("حساب دیتومان","Ditoman account"),member);
const logout=button(t("خروج","Sign out"),member);
const prefs=el("div","",member);el("h3",t("خبرنامه اختیاری","Optional newsletter"),prefs);
el("p",t("می‌خواهم خبرها و آموزش‌های دیتومان را با ایمیل دریافت کنم. هر زمان می‌توانم لغو کنم؛ دسترسی به حساب و ابزارها وابسته به این انتخاب نیست.","I would like to receive Ditoman news and lessons by email. I can unsubscribe at any time; my account and tools do not depend on this choice."),prefs);
const prefStatus=el("p","",prefs);
const subscribe=button(t("موافقم، عضو خبرنامه می‌شوم","Yes, subscribe me"),prefs);
const unsubscribe=button(t("لغو عضویت خبرنامه","Unsubscribe"),prefs);
subscribe.disabled=unsubscribe.disabled=true;
const check=el("div","",member);el("h3",t("جست‌وجوی راستی‌آزمایی‌های منتشرشده","Find published fact checks"),check);
el("p",t("فقط یک ادعای عمومی وارد کنید؛ اطلاعات شخصی یا محرمانه وارد نکنید. متن ادعا برای جست‌وجوی گزارش‌های موجود به Google Fact Check ارسال می‌شود. این ابزار حکم تازه صادر نمی‌کند.","Enter one public claim only, not personal or confidential information. The claim is sent to Google Fact Check to find existing reports. This tool does not issue a new verdict."),check);
const claim=el("textarea","",check);claim.id="dm-member-claim";claim.rows=4;
label(t("ادعا (۱۰ تا ۵۰۰ کاراکتر)","Claim (10–500 characters)"),claim,check);check.insertBefore(check.lastChild,claim);
const count=el("small","0 / 500",check);
const go=button(t("جست‌وجوی منابع","Find sources"),check);go.disabled=true;
const results=el("div","",check);results.setAttribute("aria-live","polite");
claim.addEventListener("input",()=>{let a=Array.from(claim.value);if(a.length>500)claim.value=a.slice(0,500).join("");const n=Array.from(claim.value.trim()).length;count.textContent=n+" / 500";go.disabled=n<10||attemptBusy;});
const req=async(path,data,token="")=>{
 const h={apikey:cfg.anonKey,"Content-Type":"application/json"};
 if(token)h.Authorization="Bearer "+token;
 const r=await fetch(cfg.supabaseUrl+path,{method:"POST",headers:h,body:JSON.stringify(data),cache:"no-store"});
 let value={};try{value=await r.json();}catch{}
 if(!r.ok)throw Error(value.error||"request_failed");
 return value;
};
const clear=()=>{accessToken="";emailValue="";captcha="";email.value="";code.value="";claim.value="";count.textContent="0 / 500";results.replaceChildren();member.hidden=true;sign.hidden=false;verifyBox.hidden=true;send.disabled=true;subscribe.disabled=unsubscribe.disabled=true;if(widget!==null)window.turnstile?.reset(widget);};
const loadPref=async()=>{try{const opted=await req("/rest/v1/rpc/get_newsletter_email",{},accessToken);prefStatus.textContent=opted?t("خبرنامه فعال است","Newsletter subscribed"):t("خبرنامه فعال نیست","Not subscribed");subscribe.disabled=opted===true;unsubscribe.disabled=opted!==true;}catch{prefStatus.textContent=t("وضعیت خبرنامه در دسترس نیست","Newsletter status unavailable");subscribe.disabled=unsubscribe.disabled=true;}};
const setPref=async value=>{subscribe.disabled=unsubscribe.disabled=true;try{await req("/rest/v1/rpc/set_newsletter_email",{p_opted_in:value},accessToken);await loadPref();}catch{show(t("تغییر ثبت نشد؛ دوباره تلاش کنید","Preference not saved; try again"));await loadPref();}};
subscribe.onclick=()=>setPref(true);unsubscribe.onclick=()=>setPref(false);
const script=document.createElement("script");script.src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";script.async=true;script.defer=true;
script.onload=()=>{try{widget=window.turnstile.render(cap,{sitekey:cfg.turnstileSiteKey,callback:token=>{captcha=token;send.disabled=false;},"expired-callback":()=>{captcha="";send.disabled=true;},"error-callback":()=>{captcha="";send.disabled=true;show(t("تأیید امنیتی در دسترس نیست","Security verification unavailable"));}});}catch{show(t("تأیید امنیتی در دسترس نیست","Security verification unavailable"));}};
script.onerror=()=>show(t("تأیید امنیتی در دسترس نیست","Security verification unavailable"));document.head.append(script);
send.onclick=async()=>{if(!email.checkValidity()||!email.value.trim()||!captcha)return;send.disabled=true;emailValue=email.value.trim();
try{await req("/auth/v1/otp",{email:emailValue,create_user:true,gotrue_meta_security:{captcha_token:captcha}});verifyBox.hidden=false;show(t("اگر آدرس معتبر باشد، کد ارسال می‌شود","If the address is valid, a code will be sent"));}
catch{show(t("درخواست ارسال کد انجام نشد","Could not request a code"));}
finally{captcha="";if(widget!==null)window.turnstile?.reset(widget);}};
verify.onclick=async()=>{if(!emailValue||!/^\d{6,12}$/.test(code.value.trim()))return;verify.disabled=true;try{const v=await req("/auth/v1/verify",{type:"email",email:emailValue,token:code.value.trim()});if(typeof v.access_token!=="string"||!v.user?.email_confirmed_at)throw Error("unverified");accessToken=v.access_token;code.value="";sign.hidden=true;member.hidden=false;show(t("ایمیل تأیید شد","Email verified"));await loadPref();}catch{show(t("کد نامعتبر یا منقضی شده است","Code invalid or expired"));}finally{verify.disabled=false;}};
logout.onclick=async()=>{try{await req("/auth/v1/logout?scope=local",{},accessToken);}catch{}clear();show(t("از این دستگاه خارج شدید","Signed out on this device"));};
go.onclick=async()=>{const value=claim.value.trim(),n=Array.from(value).length;if(!accessToken||n<10||n>500||attemptBusy)return;attemptBusy=true;go.disabled=true;results.replaceChildren();show(t("در حال جست‌وجوی گزارش‌ها","Searching published reviews"));try{const v=await req("/functions/v1/fact-check",{claim:value,language:lang},accessToken);
show(t("جست‌وجو انجام شد؛ حکم مستقل صادر نشده است","Search complete; no independent verdict was issued"));
if(v.status==="no_match")el("p",t("نتیجه مرتبط پیدا نشد. این موضوع درستی یا نادرستی ادعا را ثابت نمی‌کند.","No matching review found. This does not establish whether the claim is true or false."),results);
if(Array.isArray(v.matches))for(const r of v.matches){const item=el("article","",results);el("h4",r.title||r.publisher||t("گزارش منتشرشده","Published review"),item);el("p",r.claim||"",item);el("p",t("ارزیابی ناشر: ","Publisher's rating: ")+(r.rating||"—"),item);el("p",[r.publisher,r.date].filter(Boolean).join(" · "),item);try{const u=new URL(r.url);if(u.protocol==="https:"&&!u.username&&!u.password){const a=el("a",t("مشاهده منبع","Read source"),item);a.href=u.href;a.target="_blank";a.rel="noopener noreferrer";}}catch{}}
if(Number.isInteger(v.remaining))el("p",t("درخواست باقی‌مانده امروز: ","Requests remaining today: ")+v.remaining,results);
}catch(e){show(e.message==="daily_limit_reached"?t("سقف روزانه تکمیل شده است","Daily limit reached"):t("جست‌وجو در دسترس نیست؛ نتیجه‌ای صادر نشد","Search unavailable; no verdict issued"));}finally{attemptBusy=false;go.disabled=Array.from(claim.value.trim()).length<10;}};
const notice=document.querySelector(".dm-report .dm-notice");if(notice)notice.hidden=true;
})();
