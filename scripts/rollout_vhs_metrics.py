#!/usr/bin/env python3
"""Apply optional analytics instrumentation to VHS Ark's 215-page public Render mirror.
Do not embed credentials. Empty IDs = no third-party tracking requests.
"""
import os,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]/"public"
cf=os.getenv("VHS_ARK_CF_BEACON_TOKEN","").strip()
ga=os.getenv("VHS_ARK_GA4_MEASUREMENT_ID","").strip()
if cf and not re.fullmatch(r"[a-fA-F0-9]{32}",cf):raise SystemExit("Invalid public Cloudflare beacon token")
if ga and not re.fullmatch(r"G-[A-Z0-9]{7,15}",ga):raise SystemExit("Invalid GA4 public measurement ID")
pages=[root/"index.html",root/"support/index.html"]+sorted((root/"films").glob("*/index.html"))
if len(pages)!=217:raise SystemExit("Expected 217 site pages, got "+str(len(pages)))
changed=0
for page in pages:
    text=page.read_text(encoding="utf-8")
    if page.parent.name=="support":rel="../"
    elif page.parent.parent.name=="films":rel="../../"
    else:rel=""
    tag='<script defer src="'+rel+'metrics.js"></script>'
    if tag not in text:
        text=text.replace("</body>",tag+"</body>",1)
    if ga and 'name="vhs-ark-ga4-id"' not in text:
        text=text.replace("</head>",'<meta name="vhs-ark-ga4-id" content="'+ga+'"></head>',1)
    if cf and 'cloudflareinsights.com/beacon.min.js' not in text:
        snippet='<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='+"'"+'{"token":"'+cf.lower()+'"}'+"'"+'></script>'
        text=text.replace("</head>",snippet+"</head>",1)
    if "noindex" not in text:raise SystemExit("Staging noindex missing: "+str(page))
    if page.parent.parent.name=="films":
        if text.count('class="ad-slot"')!=2 or text.count("<iframe ")!=1:
            raise SystemExit("Video/ad regression: "+str(page))
    if text!=page.read_text(encoding="utf-8"):
        page.write_text(text,encoding="utf-8");changed+=1
print("Verified",len(pages),"pages with metrics.js. Updated",changed)
if not cf and not ga:print("No analytics IDs configured: NO third-party tracking is active.")
