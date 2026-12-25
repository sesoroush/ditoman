/* Iran Navigator: the opening photos and the photo rows (25 Dec 2026) */
(function(){var h=document.querySelector(".iv-hero");if(h){var s=[].slice.call(h.querySelectorAll(".iv-hs")),d=[].slice.call(h.querySelectorAll(".iv-dots button:not(.iv-stop)")),n=0,off=matchMedia("(prefers-reduced-motion:reduce)").matches,vis=true;
function load(i){[].forEach.call(s[i].querySelectorAll("[data-src],[data-srcset]"),function(x){["src","srcset"].forEach(function(k){if(x.dataset[k]){x[k]=x.dataset[k];x.removeAttribute("data-"+k)}})})}
function go(i){n=(i+s.length)%s.length;load(n);s.forEach(function(x,j){x.classList.toggle("on",j===n);d[j].classList.toggle("on",j===n)});load((n+1)%s.length)}
d.forEach(function(b,i){b.onclick=function(){go(i);off=true;h.classList.add("off")}});h.querySelector(".iv-stop").onclick=function(){off=!off;h.classList.toggle("off",off)};h.classList.toggle("off",off);
if("IntersectionObserver" in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(h);
setTimeout(function(){load(1)},2500);setInterval(function(){if(!off&&vis&&!document.hidden)go(n+1)},7000)}
[].forEach.call(document.querySelectorAll(".iv-r"),function(r){var t=r.querySelector(".iv-t");[].forEach.call(r.querySelectorAll(".iv-ar button"),function(b){b.onclick=function(){var c=t.firstElementChild.offsetWidth+14,x=getComputedStyle(t).direction==="rtl"?-1:1;t.scrollBy({left:x*b.dataset.d*c,behavior:"smooth"})}})})})();
