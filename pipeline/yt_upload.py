"""Upload a batch straight to YouTube with the YouTube Data API (free; no Metricool).

Commands
  python yt_upload.py manifest OUT_DIR   write OUT_DIR/uploads.json from OUT_DIR/meta.json
  python yt_upload.py check DIR          validate DIR/uploads.json and its files (no network)
  python yt_upload.py upload DIR         upload everything in DIR/uploads.json
  python yt_upload.py pending DIR        print "count=N", the entries in DIR/uploads.json not done yet

uploads.json
  {"videos": [
    {"file": "b6_moon.mp4",             a new upload: file, title and description are required
     "title": "What If ...?",           at most 100 characters, no < or >
     "description": "...",             at most 5,000 bytes, no < or >
     "tags": ["what if", "space"],      optional, 500 characters in total
     "privacy": "unlisted",             private | unlisted | public (default unlisted)
     "publish_at": null,                optional ISO 8601 UTC time; needs privacy "private"
     "thumbnail": "thumbnail_moon.png", optional; YouTube only accepts it on a phone-verified channel
     "captions": "b6_moon.srt",         optional English .srt
     "related": ["b6_orbit"],           optional; videos to link first: a file name (without .mp4)
                                        of this queue, or a YouTube id. Shorts list their long-form.
     "links": true},                    optional (default true); false = no links added
    {"video_id": "r0up4k5dYH4",         a video already on YouTube: only its thumbnail, captions
     "title": "What If the Moon ...?",  and/or links are added, nothing is re-uploaded. If a title
     "thumbnail": "thumbnail_moon.png",  is given, YouTube's title must match it, as a guard
     "captions": "b5_moon.srt",          against a wrong id. "links": true rewrites its live
     "links": true}                     description with links (only when asked for)

  ]}

Links to other videos (the channel is verified, 2026-12-22)
  Before a new video goes up, its description gets links to the channel's own videos:
  - 'Full story: "Title" on the channel.' (the Shorts' pointer to their long-form) becomes
    'Full story: "Title": https://www.youtube.com/watch?v=ID' when that title is on the channel
    or was uploaded earlier in this queue (long-forms go first, so Shorts can link to them);
  - a "▶️ Watch next" list (3 for a long-form, 2 for a Short) goes in above the AI-voice line:
    the "related" entries first, then the closest matches by tags and title words.
  Only public videos, and videos of this same queue, are linked, so nothing unlisted on purpose
  is exposed. If the description would go over 5,000 bytes, links are dropped until it fits.
  YouTube links in descriptions are clickable on every channel; links to other sites (the
  sources) become clickable once the channel has advanced features.
  Not possible through the API (do them in YouTube Studio): end screens, cards, a Short's
  "Related video", pinned comments and thumbnail A/B tests.

Credentials come from YT_CLIENT_ID, YT_CLIENT_SECRET and YT_REFRESH_TOKEN (made once with
yt_auth.py). Results go to DIR/results.json. An entry that already has an id there is skipped,
so running "upload" again only does what is missing.
"""
import json, os, re, sys, time

SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.force-ssl"]
CHANNEL_ID = "UCyF8bKnMvQV_AzTCPJDxCGw"
CATEGORY = "28"                       # Science & Technology
PRIVACY = ("private", "unlisted", "public")
RETRY_STATUS = {500, 502, 503, 504}
UPLOAD_CAP = {"uploadLimitExceeded"}  # the channel's daily upload cap: skip uploads, keep attaching
STOP_ALL = {"quotaExceeded", "dailyLimitExceeded", "rateLimitExceeded"}   # API quota: stop everything
CHUNK = 8 * 1024 * 1024
EXTRAS = {"synthetic", "placement"}   # optional fields: "altered content: No", "no paid placement"
MAX_FILE = 100 * 1024 * 1024 - 1      # GitHub's per-file limit; the queue lives in the repo


# ---------- files ----------
def load(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default

def save(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
    os.replace(tmp, path)

def key(v): return v.get("file") or v.get("video_id")

def is_short(v): return os.path.basename(v.get("file") or v.get("captions") or "").startswith("short")

def watch_url(v, vid):
    return f"https://www.youtube.com/shorts/{vid}" if is_short(v) else f"https://www.youtube.com/watch?v={vid}"


# ---------- manifest ----------
def make_manifest(out):
    """meta.json ({name: {title, description, tags}}, long-forms first) -> uploads.json."""
    meta = load(os.path.join(out, "meta.json"))
    if not meta:
        sys.exit(f"no meta.json in {out}")
    videos = []
    for name, m in meta.items():
        v = dict(file=f"{name}.mp4", title=m["title"], description=m["description"],
                 tags=m.get("tags", []), privacy="unlisted")
        related = list(m.get("related") or []) or ([m["parent"]] if m.get("parent") else [])
        if related:
            v["related"] = related
        thumb = f"thumbnail_{name.split('_')[1]}.png" if not name.startswith("short") else None
        if thumb and os.path.isfile(os.path.join(out, thumb)):
            v["thumbnail"] = thumb
        if os.path.isfile(os.path.join(out, f"{name}.srt")):
            v["captions"] = f"{name}.srt"
        videos.append(v)
    videos.sort(key=is_short)          # long-forms first, original order otherwise
    save(os.path.join(out, "uploads.json"), dict(videos=videos))
    print(f"wrote {out}/uploads.json: {len(videos)} videos")


def problems(d, v):
    p = []
    if v.get("video_id"):
        if not (v.get("thumbnail") or v.get("captions") or v.get("links") is True):
            p.append("an existing video needs a thumbnail, captions or \"links\": true")
    else:
        for k in ("file", "title", "description"):
            if not v.get(k):
                p.append(f"missing {k}")
    for k in ("file", "thumbnail", "captions"):
        if v.get(k):
            f = os.path.join(d, v[k])
            if not os.path.isfile(f):
                p.append(f"{k} not found: {v[k]}")
            elif os.path.getsize(f) > MAX_FILE:
                p.append(f"{v[k]} is over GitHub's 100 MB file limit")
    text = v.get("title", "") + v.get("description", "")
    if "<" in text or ">" in text:
        p.append("title/description contain < or >, which YouTube rejects")
    if len(v.get("title", "")) > 100:
        p.append("title is over 100 characters")
    if len(v.get("description", "").encode("utf-8")) > 5000:
        p.append("description is over 5,000 bytes")
    if sum(len(t) + 2 for t in v.get("tags", [])) > 500:
        p.append("tags are over 500 characters in total")
    if v.get("privacy", "unlisted") not in PRIVACY:
        p.append(f"privacy must be one of {PRIVACY}")
    if v.get("publish_at") and v.get("privacy") != "private":
        p.append('publish_at needs privacy "private"')
    rel = v.get("related", [])
    if not isinstance(rel, list) or not all(isinstance(x, str) and x for x in rel):
        p.append("related must be a list of file names or YouTube ids")
    if "links" in v and not isinstance(v["links"], bool):
        p.append("links must be true or false")
    return p

def pending(d):
    """count=N for the GitHub workflow: queued entries with no YouTube id yet (0 when there's no queue)."""
    q = load(os.path.join(d, "uploads.json")) or {}
    done = (load(os.path.join(d, "results.json")) or {}).get("videos", {})
    print(f"count={sum(1 for v in q.get('videos', []) if not (done.get(key(v), {}).get('id') or done.get(key(v), {}).get('skip')))}")

def check(d):
    q = load(os.path.join(d, "uploads.json"))
    if not q or not q.get("videos"):
        sys.exit(f"no videos in {d}/uploads.json")
    bad = 0
    for i, v in enumerate(q["videos"], 1):
        p = problems(d, v)
        bad += bool(p)
        what = v.get("title") or f"add {' + '.join(k for k in ('thumbnail', 'captions') if v.get(k))}"
        print(f"{i:2}. {'FAIL' if p else 'ok  '} {key(v)}: {what}")
        for x in p:
            print(f"      - {x}")
    print(f"{len(q['videos']) - bad} ok, {bad} with problems")
    return q if not bad else sys.exit(1)


# ---------- YouTube ----------
def youtube():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    env = {k: os.environ.get(k, "").strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    missing = [k for k, val in env.items() if not val]
    if missing:
        raise RuntimeError("missing secrets: " + ", ".join(missing))
    creds = Credentials(None, refresh_token=env["YT_REFRESH_TOKEN"], client_id=env["YT_CLIENT_ID"],
                        client_secret=env["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token",
                        scopes=SCOPES)
    return build("youtube", "v3", credentials=creds, cache_discovery=False)

def reason(e):
    try:
        return json.loads(e.content)["error"]["errors"][0]["reason"]
    except Exception:
        return ""

def body_for(v, extras):
    status = dict(privacyStatus=v.get("privacy", "unlisted"), selfDeclaredMadeForKids=False,
                  embeddable=True, license="youtube")
    if v.get("publish_at"):
        status["publishAt"] = v["publish_at"]
    if "synthetic" in extras:
        status["containsSyntheticMedia"] = False      # animated, non-realistic: "altered content" = No
    body = dict(snippet=dict(title=v["title"], description=v["description"], tags=v.get("tags", []),
                             categoryId=CATEGORY, defaultLanguage="en", defaultAudioLanguage="en"),
                status=status)
    parts = ["snippet", "status"]
    if "placement" in extras:
        body["paidProductPlacementDetails"] = dict(hasPaidProductPlacement=False)
        parts.append("paidProductPlacementDetails")
    return ",".join(parts), body

def send_video(yt, path, v):
    """Resumable upload with retries. Optional fields YouTube rejects as unknown are dropped once."""
    import http.client
    import httplib2
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload
    extras = EXTRAS                    # shared, so a field YouTube rejects is dropped for the whole batch
    while True:
        part, body = body_for(v, extras)
        req = yt.videos().insert(part=part, body=body, notifySubscribers=False,
                                 media_body=MediaFileUpload(path, mimetype="video/mp4", chunksize=CHUNK, resumable=True))
        resp, tries, shown = None, 0, -1
        try:
            while resp is None:
                try:
                    st, resp = req.next_chunk()
                    if st and int(st.progress() * 10) != shown:
                        shown = int(st.progress() * 10); print(f"    {shown * 10}%", flush=True)
                except HttpError as e:
                    if e.resp.status not in RETRY_STATUS or tries >= 8:
                        raise
                    tries += 1; time.sleep(min(60, 2 ** tries))
                except (OSError, httplib2.HttpLib2Error, http.client.HTTPException):
                    if tries >= 8:
                        raise
                    tries += 1; time.sleep(min(60, 2 ** tries))
            return resp["id"]
        except HttpError as e:
            text = str(e.content)
            dropped = {x for x, k in (("synthetic", "containsSyntheticMedia"), ("placement", "paidProductPlacement"))
                       if x in extras and e.resp.status == 400 and k in text}
            if not dropped:
                raise
            print(f"    YouTube rejected {sorted(dropped)}; retrying without", flush=True)
            extras -= dropped

def attach(yt, d, v, r, vid):
    """Set the thumbnail and add captions. Raises HttpError only for API-quota stops."""
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload
    if v.get("thumbnail") and r.get("thumbnail") != "ok":
        try:
            p = os.path.join(d, v["thumbnail"])
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(
                p, mimetype="image/png" if p.lower().endswith(".png") else "image/jpeg")).execute()
            r["thumbnail"] = "ok"
        except HttpError as e:
            if reason(e) in STOP_ALL:
                raise
            r["thumbnail"] = f"failed: {e.resp.status} {reason(e)}"
        print(f"    thumbnail {r['thumbnail']}")
    if v.get("captions") and r.get("captions") != "ok":
        try:
            yt.captions().insert(part="snippet", body=dict(snippet=dict(
                videoId=vid, language="en", name="English", isDraft=False)),
                media_body=MediaFileUpload(os.path.join(d, v["captions"]),
                                           mimetype="application/octet-stream")).execute()
            r["captions"] = "ok"
        except HttpError as e:
            if reason(e) in STOP_ALL:
                raise
            r["captions"] = f"failed: {e.resp.status} {reason(e)}"
        print(f"    captions {r['captions']}")

# ---------- links to the channel's other videos ----------
NO_WEIGHT = {"what if", "science", "shorts", "short"}
BROAD = {"space", "astronomy", "biology", "physics", "earth science", "human body", "space news",
         "ocean science", "body science", "geology", "evolution", "ocean", "nasa", "earth"}
STOP = set("what if a an the of to in on at by you your we our us it its is are was were be been could would "
           "just and or for with from how why when where do did does had have has my me this that than "
           "like who about into out up new".split())
FULL_STORY = re.compile(r'"([^"\n]{3,100})" on the channel\.')
AI_LINE = "Narration uses an AI voice"
MAX_DESC = 5000

def stem(w):
    w = w.strip("'")
    w = w[:-2] if w.endswith("'s") else w
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w

def words(t):
    t = re.sub(r"#\w+", " ", t.casefold().replace("\u2019", "'"))
    return {stem(w) for w in re.findall(r"[a-z0-9']+", t) if len(stem(w)) > 2 and stem(w) not in STOP}

def tagset(tags):
    return {t.strip().casefold() for t in tags or [] if t.strip()}

def iso_seconds(s):
    m = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", s or "")
    if not m:
        return 0
    dd, h, mi, sec = (int(x or 0) for x in m.groups())
    return ((dd * 24 + h) * 60 + mi) * 60 + sec

def clean_title(t):
    return re.sub(r"\s*#\w+", "", t).strip()

def entry(vid, title, tags, short, name=None):
    return dict(id=vid, title=title, tags=tagset(tags), short=short, name=name,
                url=f"https://www.youtube.com/shorts/{vid}" if short else f"https://www.youtube.com/watch?v={vid}")

def catalog(yt, pages=4):
    """The channel's public videos, newest first (about 10 quota units for up to 200 videos)."""
    ch = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, tok = [], None
    for _ in range(pages):
        r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        tok = r.get("nextPageToken")
        if not tok:
            break
    out = []
    for i in range(0, len(ids), 50):
        r = yt.videos().list(part="snippet,status,contentDetails", id=",".join(ids[i:i + 50])).execute()
        got = {it["id"]: it for it in r.get("items", [])}
        for vid in ids[i:i + 50]:
            it = got.get(vid)
            if not it or it.get("status", {}).get("privacyStatus") != "public":
                continue                  # never link a private or unlisted video from an earlier batch
            sn = it["snippet"]
            secs = iso_seconds(it.get("contentDetails", {}).get("duration"))
            short = 0 < secs <= 180 or "#shorts" in sn.get("title", "").casefold()
            out.append(entry(vid, sn.get("title", ""), sn.get("tags", []), short))
    return out

def score(v, x):
    common = tagset(v.get("tags")) & x["tags"]
    s = sum(0 if t in NO_WEIGHT else 1 if t in BROAD else 3 for t in common)
    return s + len(words(v.get("title", "")) & words(x["title"]))

def pick(v, pool, n, exclude):
    """Up to n videos from pool for v: its "related" ones first, then the best matches (long-forms win ties)."""
    out, seen = [], set(exclude)
    for ref in v.get("related", []):
        ref = ref[:-4] if ref.endswith(".mp4") else ref
        x = next((x for x in pool if ref in (x["id"], x["name"])), None)
        if x and x["id"] not in seen:
            out.append(x); seen.add(x["id"])
    ranked = sorted(((score(v, x) + (0 if x["short"] else 2), -i, x) for i, x in enumerate(pool)
                     if x["id"] not in seen), key=lambda t: (t[0], t[1]), reverse=True)
    out += [x for s, _, x in ranked if s >= 4]       # a real topic match, not just "space" + "what if"
    return out[:n]

def link_line(x):
    t = clean_title(x["title"])
    return f"- {t} {x['url']}" if t[-1:] in "?!." else f"- {t}: {x['url']}"

def with_links(desc, v, pool, self_id=None, short=False):
    """desc with links to the channel's videos (see the top of this file). Returns (description, ids)."""
    by_title = {}
    for x in pool:
        if x["id"] != self_id:
            by_title.setdefault(clean_title(x["title"]).casefold(), x)
    linked = []
    def full(m):
        x = by_title.get(clean_title(m.group(1)).casefold())
        if not x:
            return m.group(0)
        linked.append(x["id"])
        return f'"{m.group(1)}": {x["url"]}'
    base = FULL_STORY.sub(full, desc)
    exclude = {self_id, *linked} | {x["id"] for x in pool if x["id"] in base}
    picks = pick(v, pool, 2 if short else 3, exclude)
    lines = base.split("\n")
    at = next((i for i, ln in enumerate(lines) if ln.startswith(AI_LINE)), None)
    if at is None:
        at = len(lines) - 1 if lines and lines[-1].startswith("#") else len(lines)
    while True:
        block = ["▶️ Watch next"] + [link_line(x) for x in picks] + [""] if picks else []
        new = "\n".join(lines[:at] + block + lines[at:])
        if len(new.encode("utf-8")) <= MAX_DESC:
            return new, linked + [x["id"] for x in picks]
        if not picks:
            return desc, []               # too long even without the list: leave it as it was
        picks = picks[:-1]

def update_links(yt, vid, sn, v, pool, short):
    """Rewrite an existing video's live description with links. Returns the linked ids."""
    desc, ids = with_links(sn.get("description", ""), dict(v, tags=sn.get("tags", []), title=sn["title"]),
                           pool, self_id=vid, short=short)
    if not ids or desc == sn.get("description", ""):
        return []
    body = {k: sn[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in sn}
    body["description"] = desc
    yt.videos().update(part="snippet", body=dict(id=vid, snippet=body)).execute()
    return ids


def upload(d):
    from googleapiclient.errors import HttpError
    q = check(d)
    rpath = os.path.join(d, "results.json")
    res = load(rpath, {}) or {}
    res.setdefault("videos", {})
    try:
        yt = youtube()
        me = yt.channels().list(part="snippet", mine=True).execute().get("items", [])
        cid = me[0]["id"] if me else "?"
        res["channel"] = cid
        if cid != CHANNEL_ID:
            raise RuntimeError(f"signed in to channel {cid}, expected {CHANNEL_ID}; nothing uploaded")
    except Exception as e:
        res["error"] = f"auth: {e}"; save(rpath, res); print(res["error"]); sys.exit(2)
    res.pop("error", None)
    failed, capped = 0, False
    pool = []                          # videos that can be linked: this queue's uploads, then the channel's
    for v in q["videos"]:              # done in an earlier run of this same queue
        done = res["videos"].get(key(v), {})
        if done.get("id") and v.get("file"):
            pool.append(entry(done["id"], v["title"], v.get("tags"), is_short(v), key(v)[:-4]))
    if any(v.get("links", True) if v.get("file") else v.get("links") is True for v in q["videos"]):
        try:
            have = {x["id"] for x in pool}
            pool += [x for x in catalog(yt) if x["id"] not in have]
            res.pop("links_note", None)
        except Exception as e:
            if isinstance(e, HttpError) and reason(e) in STOP_ALL:
                res["error"] = f"{e.resp.status} {reason(e)}"; save(rpath, res); print(res["error"]); sys.exit(1)
            res["links_note"] = f"couldn't read the channel's videos, so only this queue's are linked: {str(e)[:200]}"
            print(f"    {res['links_note']}")
    for v in q["videos"]:
        r = res["videos"].setdefault(key(v), {})
        if r.get("id") or r.get("skip"):
            print(f"skip {key(v)}: {'done (' + r['url'] + ')' if r.get('id') else r.get('error')}"); continue
        try:
            if v.get("video_id"):
                vid = v["video_id"]
                print(f"attach to {vid} ({v.get('captions') or v.get('thumbnail')})", flush=True)
                items = yt.videos().list(part="snippet", id=vid).execute().get("items", [])
                live = items[0]["snippet"]["title"] if items else None
                if live is None or (v.get("title") and live.strip().casefold() != v["title"].strip().casefold()):
                    r["error"] = "video not found" if live is None else f"title mismatch: YouTube has {live!r}"
                    r["skip"] = True       # permanent: don't retry every 4 hours
                    failed += 1; save(rpath, res); print(f"    SKIPPED: {r['error']}"); continue
                attach(yt, d, v, r, vid)
                if v.get("links") is True and "links" not in r:
                    known = next((x for x in pool if x["id"] == vid), None)
                    try:
                        ids = update_links(yt, vid, items[0]["snippet"], v, pool,
                                           known["short"] if known else is_short(v))
                        r["links"] = ids or "nothing to add"
                    except HttpError as e:
                        if reason(e) in STOP_ALL:
                            raise
                        r["links"] = f"failed: {e.resp.status} {reason(e)}"
                    print(f"    links {r['links']}")
            else:
                if capped:
                    r["error"] = "waiting: YouTube's daily upload limit"; failed += 1; continue
                print(f"upload {v['file']}: {v['title']}", flush=True)
                send, ids = v, []
                if v.get("links", True):
                    try:                   # a links problem must never stop the upload itself
                        desc, ids = with_links(v["description"], v, pool, short=is_short(v))
                        send = dict(v, description=desc)
                    except Exception as e:
                        print(f"    links skipped: {str(e)[:200]}")
                try:
                    vid = send_video(yt, os.path.join(d, v["file"]), send)
                except HttpError as e:
                    if reason(e) in UPLOAD_CAP:
                        capped = True
                        r["error"] = "waiting: YouTube's daily upload limit"; failed += 1; save(rpath, res)
                        print("    YouTube's daily upload limit is reached; uploads wait for the next run")
                        continue
                    raise
                # record the id at once, so a later failure can never cause a second upload
                r.update(id=vid, url=watch_url(v, vid), title=v["title"], privacy=v.get("privacy", "unlisted"),
                         links=ids)
                r.pop("error", None); save(rpath, res)
                pool.insert(0, entry(vid, v["title"], v.get("tags"), is_short(v), key(v)[:-4]))
                print(f"    done: {r['url']}", flush=True)
                attach(yt, d, v, r, vid)
        except HttpError as e:
            r["error"] = f"{e.resp.status} {reason(e) or str(e)[:300]}"; failed += 1; save(rpath, res)
            print(f"    FAILED: {r['error']}")
            if reason(e) in STOP_ALL:
                print("    API quota reached; stopping"); break
            continue
        except Exception as e:
            r["error"] = str(e)[:300]; failed += 1; save(rpath, res); print(f"    FAILED: {r['error']}"); continue
        r.update(id=vid, url=watch_url(v, vid))
        r.pop("error", None)
        save(rpath, res)
    done = sum(1 for v in q["videos"] if res["videos"].get(key(v), {}).get("id"))
    res["summary"] = f"{done} of {len(q['videos'])} done"
    save(rpath, res)
    print(res["summary"])
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    cmds = {"manifest": make_manifest, "check": check, "upload": upload, "pending": pending}
    if len(sys.argv) != 3 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](sys.argv[2])
