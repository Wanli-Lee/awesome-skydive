"""Editorial checks for the real-time guide, independent of a task's primary domain."""

import re

if __package__:
    from . import catalog
else:
    import catalog

SKILLS = ("monitor", "event", "together", "change", "memory", "predict", "fusion", "intervene")
X_STATUS = re.compile(r"https://x\.com/[A-Za-z0-9_]{1,15}/status/([0-9]+)")
BASIS = {
    "screen": ["On screen", "操作画面"],
    "replay": ["Test replay", "测试回放"],
    "frames": ["Sampled frames", "抽样静帧"],
    "account": ["Described by author", "作者描述"],
    "log": ["Task log", "任务记录"],
}
require = catalog.require


def bilingual(row, fields, context):
    for field in fields:
        text = row.get(field)
        require(isinstance(text, list) and len(text) == 2 and all(catalog.plain(s) for s in text),
                f"Missing bilingual {field} in {context}")


def chapter_ranges(videos):
    """Cue times use the original video clock, including for multi-task recordings."""
    ranges = {}
    for parent, media in videos.items():
        chapters = media.get("chapters", {parent: 0})
        for code, start in chapters.items():
            end = min((t for t in chapters.values() if t > start), default=media["seconds"])
            ranges[code] = (parent, start, end)
    return ranges


def review(spec, records, videos, references, watch, guides):
    """Join only reviewed IDs. The evidence for timing can differ from that for fieldwork."""
    require(isinstance(spec, dict) and set(spec) == {"groups", "pair", "walkthroughs"}, "Check real-time guide keys")
    groups = spec["groups"]
    require(isinstance(groups, dict) and set(groups) == set(SKILLS), "Check the eight real-time skills")
    tracks = catalog.tracks(records)
    ranges = chapter_ranges(videos)
    rows = {}
    skills_by_id = {}
    result = {}
    matches = []
    for key in SKILLS:
        group = groups[key]
        require(isinstance(group, dict) and set(group) == {"label", "rule", "probe", "finding", "entries"},
                f"Check real-time group {key}")
        bilingual(group, ("label", "rule", "probe", "finding"), key)
        require(isinstance(group["entries"], list), f"Check entries in {key}")
        entries = []
        for item in group["entries"]:
            require(isinstance(item, dict) and set(item) <= {"id", "basis", "comparison", "cue", "note", "xclip"},
                    f"Unexpected field in {key}")
            code = item.get("id")
            require(isinstance(code, str) and code in records and tracks[code]["track"] != "archive",
                    f"Unavailable real-time case {code}")
            require(code not in rows, f"Repeated real-time case {code}")
            bilingual(item, ["note"], code)
            require(isinstance(item.get("basis"), str) and item["basis"] in BASIS, f"Check timing basis for {code}")
            require(item.get("comparison", True) is True, f"Only mark comparisons on {code}")
            record = records[code]
            row = {**item, **tracks[code], **{k: record[k] for k in ("en", "zh", "source", "status", "apps")}}
            if code in references:
                row["reference"] = references[code]
            if "cue" in item:
                require(code in ranges, f"No recording for {code}")
            else:
                require(item["basis"] not in ("screen", "replay", "frames"), f"Missing recording cue for {code}")
            if code in ranges:
                parent, start, end = ranges[code]
                cue = item.get("cue", start)
                require(type(cue) is int and start <= cue < end, f"Cue outside chapter for {code}")
                media = videos[parent]
                source = records[parent]["source"]
                url = media.get("url", source["url"])
                row.update(watch=watch(url, cue), credit=media.get("credit", source["credit"]))
            if "xclip" in item:
                clip = item["xclip"]
                require(isinstance(clip, dict) and set(clip) - {"steps"} == {"label", "url", "cue", "seconds"},
                        f"Check alternate clip fields for {code}")
                bilingual(clip, ["label"], code)
                alternate = X_STATUS.fullmatch(clip["url"]) if isinstance(clip["url"], str) else None
                primary = X_STATUS.fullmatch(row.get("watch", ""))
                require(alternate and (not primary or primary[1] != alternate[1]),
                        f"Provide a separate public X recording for {code}")
                require(type(clip["cue"]) is int and type(clip["seconds"]) is int
                        and 0 <= clip["cue"] < clip["seconds"], f"Check alternate clip time for {code}")
                if "steps" in clip:
                    require(isinstance(clip["steps"], list) and 2 <= len(clip["steps"]) <= 4,
                            f"Check alternate clip steps for {code}")
                    previous = clip["cue"] - 1
                    for step in clip["steps"]:
                        require(isinstance(step, list) and len(step) == 3 and type(step[0]) is int
                                and previous < step[0] < clip["seconds"] and all(catalog.plain(s) for s in step[1:]),
                                f"Check alternate clip step for {code}")
                        previous = step[0]
            if "xclip" in item or X_STATUS.fullmatch(row.get("watch", "")):
                row["xVideo"] = True
            if not item.get("comparison"):
                matches.append(code)
            entries.append(row)
            rows[code] = row
            skills_by_id[code] = key
        result[key] = {**group, "entries": entries}

    pair = spec["pair"]
    require(isinstance(pair, list) and len(pair) == 2, "Provide two real-time comparisons")
    trials = []
    for trial in pair:
        fields = ("task", "skydive", "cua", "takeaway")
        require(isinstance(trial, dict) and set(trial) == {"id", *fields}, "Check side-by-side trial")
        code = trial["id"]
        require(isinstance(code, str) and code in rows and "cue" in rows[code], f"Missing trial cue for {code}")
        bilingual(trial, fields, code)
        row = rows[code]
        trials.append({**trial, "watch": row["watch"], "cue": row["cue"]})
    require(trials[0]["id"] in matches and trials[1]["id"] not in matches, "Show a match and a control")
    require(isinstance(spec["walkthroughs"], list) and spec["walkthroughs"], "Choose some walkthroughs")
    stories = {}
    for story in spec["walkthroughs"]:
        require(isinstance(story, dict) and set(story) == {"id", "lesson"}, "Check walkthrough fields")
        code = story["id"]
        require(isinstance(code, str) and code in rows and "cue" in rows[code]
                and code in guides and code not in stories, f"Check walkthrough for {code}")
        bilingual(story, ("lesson",), f"walkthrough {code}")
        parent, start, end = ranges[code]
        url = videos[parent].get("url", records[parent]["source"]["url"])
        steps = guides[code]["steps"]
        require(all(start <= step[0] < end for step in steps), f"Check walkthrough times for {code}")
        stories[code] = {"title": guides[code]["title"], "skill": skills_by_id[code], "lesson": story["lesson"],
                         "steps": [[*step, watch(url, step[0])] for step in steps]}
    require({item["skill"] for item in stories.values()} == set(SKILLS), "Include a walkthrough per skill")
    primary = {code for code, record in records.items() if record["category"] == "live"}
    scope = {
        "sources": len({r["source"]["url"] for r in rows.values()}),
        "domains": len({records[code]["category"] for code in matches}),
        "live": len(primary),
        "reviewedLive": len(primary.intersection(rows)),
        "liveMatches": len(primary.intersection(matches)),
    }
    return {"groups": result, "matches": matches, "pair": trials, "basis": BASIS,
            "walkthroughs": stories, "scope": scope}
