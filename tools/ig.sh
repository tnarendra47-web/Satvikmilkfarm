#!/usr/bin/env bash
# Direct Instagram Graph API helper for @satvik_milk_farm.
# The access token is injected by the cloud proxy for graph.facebook.com; it is never stored here.
# Usage:
#   ig.sh info
#   ig.sh recent [n]
#   ig.sh image  <public_jpg_url> <caption_file>
#   ig.sh reel   <public_mp4_url> <caption_file> [cover_jpg_url]
#   ig.sh carousel <caption_file> <jpg_url> <jpg_url> ...   (2-10 images)
#   ig.sh story  <public_jpg_url>
#   ig.sh comments <media_id>
#   ig.sh fb_photo <jpg_url> <caption_file>   | fb_video <mp4_url> <caption_file>
#   ig.sh fb_album <caption_file> <jpg_url>...  | fb_recent [n]   (Facebook page 1418221271367265)
set -euo pipefail
IG=17841473536422005; PAGE=1418221271367265; G=https://graph.facebook.com/v21.0
pt(){ curl -s "$G/$PAGE?fields=access_token" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("access_token",""))'; }  # page token derived at runtime, never printed
publish(){ local cid=$1
  for i in $(seq 1 40); do
    s=$(curl -s "$G/$cid?fields=status_code" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("status_code",""))')
    [ "$s" = FINISHED ] && break; [ "$s" = ERROR ] && { echo "container ERROR"; exit 1; }; sleep 5; done
  curl -s -X POST "$G/$IG/media_publish" --data-urlencode "creation_id=$cid"; echo; }
case "${1:-}" in
  info) curl -s "$G/$IG?fields=username,name,followers_count,media_count"; echo;;
  recent) curl -s "$G/$IG/media?fields=id,media_type,permalink,timestamp,like_count,comments_count&limit=${2:-5}"; echo;;
  image) cid=$(curl -s -X POST "$G/$IG/media" --data-urlencode "image_url=$2" --data-urlencode "caption@$3" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or d)'); echo "container $cid"; publish "$cid";;
  reel) args=(--data-urlencode "media_type=REELS" --data-urlencode "video_url=$2" --data-urlencode "caption@$3" --data-urlencode "share_to_feed=true"); [ -n "${4:-}" ] && args+=(--data-urlencode "cover_url=$4")
        cid=$(curl -s -X POST "$G/$IG/media" "${args[@]}" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or d)'); echo "container $cid"; publish "$cid";;
  carousel) cap=$2; shift 2; kids=()
        for u in "$@"; do k=$(curl -s -X POST "$G/$IG/media" --data-urlencode "image_url=$u" --data-urlencode "is_carousel_item=true" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or d)'); echo "item $k"; kids+=("$k"); done
        for k in "${kids[@]}"; do for i in $(seq 1 30); do s=$(curl -s "$G/$k?fields=status_code" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("status_code",""))'); [ "$s" = FINISHED ] && break; sleep 3; done; done
        cid=$(curl -s -X POST "$G/$IG/media" --data-urlencode "media_type=CAROUSEL" --data-urlencode "children=$(IFS=,; echo "${kids[*]}")" --data-urlencode "caption@$cap" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or d)'); echo "container $cid"; publish "$cid";;
  story) cid=$(curl -s -X POST "$G/$IG/media" --data-urlencode "media_type=STORIES" --data-urlencode "image_url=$2" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or d)'); echo "container $cid"; publish "$cid";;
  comments) curl -s "$G/$2/comments?fields=id,text,username,timestamp"; echo;;
  # Facebook page (the proxy key is the Satvik Milk Farm page token)
  fb_photo) curl -s -X POST "$G/$PAGE/photos" --data-urlencode "access_token=$(pt)" --data-urlencode "url=$2" --data-urlencode "message@$3"; echo;;
  fb_video) curl -s -X POST "$G/$PAGE/videos" --data-urlencode "access_token=$(pt)" --data-urlencode "file_url=$2" --data-urlencode "description@$3"; echo;;
  fb_album) # fb_album <caption_file> <jpg_url> <jpg_url> ...
        cap=$2; shift 2; ids=(); P=$(pt)
        for u in "$@"; do ids+=("$(curl -s -X POST "$G/$PAGE/photos" --data-urlencode "access_token=$P" --data-urlencode "url=$u" --data-urlencode "published=false" | python3 -c 'import sys,json;print(json.load(sys.stdin)["id"])')"); done
        args=(--data-urlencode "access_token=$P" --data-urlencode "message@$cap"); i=0; for id in "${ids[@]}"; do args+=(--data-urlencode "attached_media[$i]={\"media_fbid\":\"$id\"}"); i=$((i+1)); done
        curl -s -X POST "$G/$PAGE/feed" "${args[@]}"; echo;;
  fb_recent) curl -s -G "$G/$PAGE/published_posts" --data-urlencode "access_token=$(pt)" --data-urlencode "fields=id,message,created_time,permalink_url" --data-urlencode "limit=${2:-5}"; echo;;
  *) sed -n 2,14p "$0";;
esac
