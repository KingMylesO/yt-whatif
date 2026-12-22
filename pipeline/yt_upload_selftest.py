"""Offline check of yt_upload's description links (no network, no Google libraries needed).

  python3 pipeline/yt_upload_selftest.py

Runs a fake batch 10 upload against a fake channel and prints the descriptions it would send.
"""
import json, os, sys, tempfile, types

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

# stand-ins for the Google client libraries
class HttpError(Exception):
    def __init__(self, status=400, content=b"{}"):
        self.resp = types.SimpleNamespace(status=status); self.content = content
g = types.ModuleType("googleapiclient"); ge = types.ModuleType("googleapiclient.errors")
gh = types.ModuleType("googleapiclient.http"); ge.HttpError = HttpError
gh.MediaFileUpload = lambda *a, **k: None
sys.modules.update({"googleapiclient": g, "googleapiclient.errors": ge, "googleapiclient.http": gh})
sys.path.insert(0, HERE)
import yt_upload as U

class Call:
    def __init__(self, value): self.value = value
    def execute(self): return self.value() if callable(self.value) else self.value

class FakeYT:
    """A channel with three public videos and one unlisted one."""
    def __init__(self):
        self.vids = {
            "PUBLONG0001": dict(title="What If Earth Had Two Moons?", tags=["two moons", "Moon", "tides", "space", "what if"],
                                dur="PT8M40S", priv="public"),
            "PUBSHORT001": dict(title="What If You Fell Into Jupiter? #shorts", tags=["Jupiter", "gas giant", "space"],
                                dur="PT48S", priv="public"),
            "PUBLONG0002": dict(title="What If Humans Could Regrow Limbs?", tags=["regeneration", "axolotl", "human body",
                                "evolution", "biology", "what if"], dur="PT9M2S", priv="public"),
            "UNLISTED001": dict(title="What If the Moon Was Made of Asteroid?", tags=["asteroid", "Moon", "quasi-moon"],
                                dur="PT9M", priv="unlisted"),
        }
        self.updates, self.n = [], 0
    def channels(self): return self
    def playlistItems(self): return self
    def videos(self): return self
    def list(self, part=None, mine=None, playlistId=None, id=None, **k):
        if mine and part == "snippet":
            return Call({"items": [{"id": U.CHANNEL_ID}]})
        if mine:
            return Call({"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "UU"}}}]})
        if playlistId:
            return Call({"items": [{"contentDetails": {"videoId": i}} for i in self.vids]})
        ids = id.split(",")
        return Call({"items": [{"id": i, "snippet": dict(title=self.vids[i]["title"], tags=self.vids[i]["tags"],
                                                         description=self.vids[i].get("desc", ""), categoryId="28"),
                                "status": {"privacyStatus": self.vids[i]["priv"]},
                                "contentDetails": {"duration": self.vids[i]["dur"]}} for i in ids if i in self.vids]})
    def update(self, part, body):
        self.updates.append(body); return Call({})

def main():
    meta = json.load(open(os.path.join(REPO, "reports/b10_assets/meta.json"), encoding="utf-8"))
    yt = FakeYT(); sent = {}
    def fake_send(yt_, path, v):
        yt.n += 1; vid = f"NEW{yt.n:08d}"; sent[os.path.basename(path)] = v["description"]
        yt.vids[vid] = dict(title=v["title"], tags=v["tags"], dur="PT9M" if "short" not in path else "PT50S", priv="unlisted")
        return vid
    U.youtube = lambda: yt; U.send_video = fake_send; U.attach = lambda *a: None
    with tempfile.TemporaryDirectory() as d:
        json.dump(meta, open(os.path.join(d, "meta.json"), "w"))
        for n in meta:
            open(os.path.join(d, n + ".mp4"), "wb").close()
        U.make_manifest(d)
        try:
            U.upload(d)
        except SystemExit as e:
            assert not e.code, f"upload exited with {e.code}"
        res = json.load(open(os.path.join(d, "results.json")))
    ok = True
    def expect(cond, what):
        nonlocal ok
        print(("ok   " if cond else "FAIL ") + what); ok &= bool(cond)
    tail, quasi = sent["b10_tail.mp4"], sent["b10_quasimoon.mp4"]
    expect("PUBLONG0002" in tail, "the tails long-form links the related public long-form (regrow limbs)")
    expect("PUBLONG0001" in quasi and "UNLISTED001" not in quasi, "quasi-moon links the Moon video, never the unlisted one")
    st = sent["short_b10_tail.mp4"]
    expect('"What If Humans Kept Their Tails?": https://www.youtube.com/watch?v=NEW00000002' in st,
           "the tails Short's 'Full story' line links its long-form from this same batch")
    expect(st.index("▶️ Watch next") < st.index(U.AI_LINE), "Watch next sits above the AI-voice line")
    expect(all(len(x.encode()) <= 5000 for x in sent.values()), "every description is within 5,000 bytes")
    expect(all(r.get("links") is not None for r in res["videos"].values()), "results record what was linked")
    long_d = "x" * 4990 + "\n\nNarration uses an AI voice."
    expect(U.with_links(long_d, dict(title="What If Earth Had Two Moons?", tags=["two moons"]),
                        [U.entry("PUBLONG0001", "What If Earth Had Two Moons?", ["two moons"], False)])[0] == long_d,
           "a description near the limit is left as it was")
    print("\n--- short_b10_tail description as it would be sent ---\n" + st)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
