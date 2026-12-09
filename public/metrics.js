/* VHS Ark analytics: consent-controlled GA4, not an ad-click recorder.
   Cloudflare Web Analytics is separately injected when its beacon is configured. */
(()=>{
  "use strict";
  const meta=document.querySelector('meta[name="vhs-ark-ga4-id"]');
  const id=meta?.content||"";
  const valid=/^G-[A-Z0-9]{7,15}$/.test(id);
  const key="vhs-ark-analytics-consent-v1";
  let enabled=false;
  const clean=(input)=>{
    const q=String(input||"").toLowerCase().replace(/\s+/g," ").trim();
    // Reject contact details, URLs, lengthy or unusually personal queries.
    if(q.length<3||q.length>55||q.split(" ").length>5||/[@:/\\]/.test(q)||/\d{5,}/.test(q))return null;
    if(!/^[a-z0-9 '\\-]+$/.test(q))return null;
    return q;
  };
  const emit=(name,fields)=>{
    if(enabled&&typeof window.gtag==="function")window.gtag("event",name,fields);
  };
  window.VHSArkMetrics={
    search:(query,resultCount)=>{
      const safe=clean(query);
      if(safe)emit("view_search_results",{search_term:safe,results_count:Math.max(0,Math.min(215,Number(resultCount)||0))});
    }
  };
  if(!valid)return;
  const launch=()=>{
    if(enabled)return;
    enabled=true;
    window.dataLayer=window.dataLayer||[];
    window.gtag=function(){window.dataLayer.push(arguments)};
    window.gtag("js",new Date());
    window.gtag("config",id,{send_page_view:true});
    const script=document.createElement("script");
    script.async=true;
    script.src="https://www.googletagmanager.com/gtag/js?id="+encodeURIComponent(id);
    document.head.appendChild(script);
    document.addEventListener("click",(event)=>{
      const link=event.target.closest?.('a[href]');
      if(!link)return;
      let url;
      try{url=new URL(link.href,document.baseURI)}catch(_){return}
      if(["youtube.com","www.youtube.com"].includes(url.hostname)&&url.pathname==="/watch"){
        const video=url.searchParams.get("v");
        if(/^[A-Za-z0-9_-]{11}$/.test(video||""))emit("vhs_outbound_youtube",{video_id:video});
      }
    });
  };
  let choice="";
  try{choice=localStorage.getItem(key)||""}catch(_){}
  if(choice==="yes"){launch();return}
  if(choice==="no")return;
  // No GA4 libraries or identifiers are transmitted unless visitors opt in.
  const notice=document.createElement("div");
  notice.setAttribute("role","region");
  notice.setAttribute("aria-label","Optional analytics");
  notice.className="vhs-analytics-notice";
  notice.innerHTML='<p>Help VHS Ark learn which tapes visitors enjoy? Optional Google Analytics measures pages and archive searches. No ads are enabled by this choice.</p><div><button type="button" data-choice="yes">Allow analytics</button><button type="button" data-choice="no">Not now</button></div>';
  notice.addEventListener("click",(event)=>{
    const choice=event.target?.getAttribute?.("data-choice");
    if(!choice)return;
    if(choice==="yes"){
      try{localStorage.setItem(key,"yes")}catch(_){}
      launch();
    }else{
      try{localStorage.setItem(key,"no")}catch(_){}
    }
    notice.remove();
  });
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>document.body.appendChild(notice),{once:true});
  else document.body.appendChild(notice);
})();