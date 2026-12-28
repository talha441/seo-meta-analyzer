#!/usr/bin/env python3
import argparse,json,re,sys,urllib.request
def analyze_html(html):
    def tag(p):
        m=re.search(p,html,re.I|re.S)
        return re.sub(r"\s+"," ",m.group(1)).strip() if m else None
    title=tag(r"<title[^>]*>(.*?)</title>")
    desc=None
    m=re.search(r'<meta[^>]+name=["\']description["\'][^>]*>',html,re.I)
    if m:
        c=re.search(r'content=["\']([^"\']*)',m.group(0),re.I)
        desc=c.group(1) if c else None
    og=len(re.findall(r'property=["\']og:',html,re.I))
    h1=len(re.findall(r"<h1[ >]",html,re.I))
    imgs=re.findall(r"<img[^>]*>",html,re.I)
    alt=sum(1 for i in imgs if re.search(r'alt=["\'][^"\']+',i,re.I))
    score=sum([25 if title and 30<=len(title)<=65 else 10 if title else 0,
               25 if desc and 70<=len(desc)<=170 else 10 if desc else 0,
               20 if og>=3 else og*5,
               15 if h1==1 else 5 if h1 else 0,
               15 if imgs and alt==len(imgs) else 8 if alt else 0])
    return {"score":score,"title":title,"title_length":len(title or ""),"description":desc,"description_length":len(desc or ""),"open_graph_tags":og,"h1_count":h1,"images":len(imgs),"images_with_alt":alt}
def main():
    a=argparse.ArgumentParser();a.add_argument("url");x=a.parse_args()
    url=x.url if "://" in x.url else "https://"+x.url
    req=urllib.request.Request(url,headers={"User-Agent":"SEOMetaAnalyzer/1.0"})
    html=urllib.request.urlopen(req,timeout=15).read().decode("utf-8","ignore")
    print(json.dumps({"url":url,**analyze_html(html)},indent=2));return 0
if __name__=="__main__":sys.exit(main())
