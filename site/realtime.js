(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const data = JSON.parse($("dataset").textContent);
  const groups = Object.entries(data.groups);
  const reviewed = groups.flatMap(([, group]) => group.entries);
  const hits = rows => rows.filter(row => !row.comparison);
  const visual = row => ["screen", "replay", "frames"].includes(row.basis);
  const field = row => row.track === "field";
  const matched = hits(reviewed);
  const fields = ["medium", "result", "evidence", "track"];
  const clear = Object.fromEntries(fields.map(key => [key, ""]));
  const focusSkills = ["together", "memory", "predict"];
  const xPosts = rows => new Set(rows.flatMap(r => [r.watch, r.xclip?.url])
    .filter(url => url?.startsWith("https://x.com/"))).size;
  const own = (obj, key) => Object.prototype.hasOwnProperty.call(obj, key);
  const txt = value => String(value).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
  const original = url => `href="${txt(url)}" target="_blank" rel="noopener noreferrer"`;
  const time = s => {
    const minutes = Math.floor(s / 60);
    const two = n => String(n).padStart(2, "0");
    return (minutes < 60 ? minutes : Math.floor(minutes / 60) + ":" + two(minutes % 60)) + ":" + two(s % 60);
  };
  const library = () => "./" + (location.protocol === "file:" ? "index.html" : "") + "?lang=" + state.lang;
  const locale = navigator.language?.startsWith("zh") ? "zh" : "en";
  let state = read();
  const t = (en, zh) => state.lang === "zh" ? zh : en;
  const label = pair => txt(t(...pair));

  function read() {
    const params = new URLSearchParams(location.search);
    const lang = params.get("lang");
    const skill = params.get("skill");
    const result = {lang: ["zh", "en"].includes(lang) ? lang : locale,
      story: own(data.walkthroughs, params.get("story")) ? params.get("story") : "",
      skill: own(data.groups, skill) || skill === "focus" ? skill : ""};
    for (const key of fields) {
      const value = params.get(key);
      result[key] = Array.from($(key).options).some(option => option.value === value) ? value : "";
    }
    return result;
  }

  function url(changes) {
    const values = Object.entries({...state, ...changes}).filter(([, value]) => value);
    return "?" + new URLSearchParams(values);
  }

  function alternate(row) {
    const clip = row.xclip;
    return clip ? `<a class="rt-alt" ${original(clip.url)}>▶ ${label(clip.label)} · X ${time(clip.cue)} ↗</a>` : "";
  }

  let dark = matchMedia("(prefers-color-scheme: dark)").matches;
  try {
    const saved = localStorage.getItem("awesome-skydive-theme");
    if (saved) dark = saved === "dark";
  } catch { /* Private browsing */ }

  function theme() {
    document.documentElement.dataset.theme = dark ? "dark" : "light";
    $("theme").textContent = dark ? "☀" : "☾";
    $("theme").title = dark ? t("Light theme", "浅色模式") : t("Dark theme", "深色模式");
    $("theme").setAttribute("aria-label", $("theme").title);
  }

  function heading() {
    document.documentElement.lang = t("en", "zh-CN");
    document.querySelectorAll("[data-en]").forEach(el => { el.textContent = el.dataset[state.lang]; });
    document.title = $("title").textContent + " · Awesome Skydive";
    $("language").textContent = t("中文", "EN");
    $("home").href = $("library-link").href = library();
    $("md").href = "https://github.com/Wanli-Lee/awesome-skydive/blob/main/REALTIME" + t("", ".zh-CN") + ".md";
    $("all-link").href = library() + "&view=cases&collection=realtime";
    $("all-link").textContent = t("All matches in the library", "在案例库查看全部符合项") + " →";
    $("domain").href = library() + "&view=cases&category=live";
    const {sources, domains, live, reviewedLive, liveMatches} = data.scope;
    const other = matched.length - liveMatches;
    $("scope").textContent = t(
      `We reviewed ${reviewed.length} tasks from ${sources} source URLs. Of ${live} cases filed under Live reactions, ${reviewedLive} are in this review and ${liveMatches} meet a rule. Another ${other} matches come from other domains. Matches span ${domains} domains. Visual evidence and fieldwork are subsets of the matches.`,
      `共复核 ${sources} 个来源中的 ${reviewed.length} 项任务。主分类「实时响应」有 ${live} 条，本次复核其中 ${reviewedLive} 条，符合条件 ${liveMatches} 条。另有 ${other} 条符合项来自其他领域，合计覆盖 ${domains} 个领域。有画面证据和真实业务两项都从符合条件的记录中统计。`
    );
    $("submit").href = library() + "&submit=pr";
    theme();
    const shortcuts = [
      [{}, reviewed.length, t("reviewed", "条已复核")],
      [{result: "match"}, matched.length, t("matches", "条符合条件")],
      [{result: "match", evidence: "visual"}, matched.filter(visual).length, t("visual matches", "条有画面证据")],
      [{result: "match", track: "field"}, matched.filter(field).length, t("in fieldwork", "条真实业务")]
    ];
    const inspect = query => url({story: "", skill: "", ...clear, ...query}) + "#inspect";
    $("jump").innerHTML = shortcuts.map(([query, count, text]) =>
      `<a href="${txt(inspect(query))}"><b>${count}</b> ${text} ↓</a>`
    ).join("");
    const count = reviewed.filter(row => row.xVideo).length;
    $("x-clips").textContent = t(`▶ X videos · ${count} tasks ↓`, `▶ 有 X 视频的 ${count} 项任务 ↓`);
    $("x-clips").href = inspect({medium: "x"});
    $("focus-link").href = inspect({skill: "focus"});
    const focusX = groups.filter(([skill]) => focusSkills.includes(skill))
      .flatMap(([, group]) => group.entries).filter(row => row.xVideo);
    $("focus-x").href = inspect({skill: "focus", medium: "x"});
    $("focus-x").textContent = t(`These three on X · ${focusX.length} tasks ↓`, `只看这三项的 X 视频 · ${focusX.length} 条 ↓`);
    $("clips").innerHTML = Object.entries(data.walkthroughs).map(([id, clip], i) =>
      `<button data-story="${id}"><span>${String(i + 1).padStart(2,"0")}</span>${label(clip.title)}</button>`
    ).join("");
    walkthrough();
    $("trials").innerHTML = data.pair.map(trial => `
      <article class="rt-trial">
        <div class="rt-line">
          <h3>${label(trial.task)}</h3>
          <a ${original(trial.watch)}>▶ ${time(trial.cue)} · X ↗</a>
        </div>
        <div class="rt-score"><span>Skydive</span><b>${label(trial.skydive)}</b>
          <span>Computer Use</span><b>${label(trial.cua)}</b></div>
        <p>${label(trial.takeaway)}</p>
      </article>`).join("");
    $("skills").innerHTML = groups.map(([key, group]) => {
      const count = hits(group.entries).length;
      return `<button type="button" data-skill="${key}"><span>${label(group.label)}</span><b>${count}</b></button>`;
    }).join("");
  }

  function walkthrough() {
    const id = state.story || Object.keys(data.walkthroughs)[0];
    for (const el of $("clips").children) el.setAttribute("aria-pressed", String(el.dataset.story === id));
    const clips = $("clips");
    const selected = clips.querySelector('[aria-pressed=true]');
    const top = selected.getBoundingClientRect().top - clips.getBoundingClientRect().top;
    if (top < 0 || top + selected.offsetHeight > clips.clientHeight) {
      clips.scrollTop += top - (clips.clientHeight - selected.offsetHeight) / 2;
    }
    const row = reviewed.find(r => r.id === id);
    const {skill, lesson, steps: moments} = data.walkthroughs[id];
    const more = url({story: "", skill, ...clear});
    const reference = row.reference ? `<a class="text" ${original(row.reference[2])}>${label(row.reference)} ↗</a>` : "";
    const steps = list => list.map(([second, en, zh, href]) =>
      `<li><a ${original(href || row.xclip.url)}>${time(second)} ↗</a><span>${txt(t(en, zh))}</span></li>`).join("");
    const secondClock = row.xclip?.steps ?
      `<div class="rt-second">${alternate(row)}<ol>${steps(row.xclip.steps)}</ol></div>` : "";
    $("timeline").innerHTML = `
      <div class="rt-caption"><b>${row.comparison ? t("Comparison", "对照") : t("Match", "符合条件")}</b>
        <span>${label(data.basis[row.basis])}</span><span>${txt(row.credit)}</span>
        <a class="text" href="${txt(more)}#inspect">${label(data.groups[skill].label)} ↓</a></div>
      <h3>${txt(row[state.lang].title)}</h3>
      ${secondClock ? `<a class="rt-first" ${original(row.watch)}>▶ ${t("Primary recording", "主录像")} · ${time(moments[0][0])} ↗</a>` : ""}
      <ol>${steps(moments)}</ol>
      ${secondClock}
      <p>${label(lesson)}</p>
      <div class="rt-actions">
        <a class="primary" ${original(row.watch)}>▶ ${t("Watch original", "看原片")} ↗</a>
        <a class="text" href="${library()}&amp;view=cases&amp;id=${id}">${id} · ${t("Case details", "案例详情")}</a>
        ${secondClock ? "" : alternate(row)}${reference}
      </div>`;
  }

  function card(row) {
    const source = row.source;
    const record = row[state.lang];
    const type = row.comparison ? t("Comparison", "对照") : t("Match", "符合条件");
    const setting = row.field ? label(row.field.role) : row.sample ? t("Test data", "测试数据") : t("Demo", "公开 Demo");
    const scope = row.field ? `<p>${label(row.field.scope)}</p>` : "";
    const point = row.cue === undefined ? t("Full segment", "整段视频") : time(row.cue) + " · " + t("Watch", "看原片");
    const watch = row.watch ? `<a class="rt-watch" ${original(row.watch)}>▶ ${point} ↗</a>` : "";
    const reference = row.reference && row.reference[2] !== row.xclip?.url ?
      `<a ${original(row.reference[2])}>${label(row.reference)} ↗</a>` : "";
    const credit = row.credit && row.credit !== source.credit ? ` · ${t("Video", "录屏")} ${txt(row.credit)}` : "";
    const link = `${library()}&amp;view=cases&amp;id=${row.id}`;
    return `<article id="${row.id}" class="rt-card${row.comparison ? " rt-compare" : ""}">
      <div class="rt-caption"><b>${type}</b><span>${label(data.basis[row.basis])}</span>
        <span>${row.field ? t("Fieldwork", "真实业务") + " · " : ""}${setting}</span></div>
      <h4><a href="${link}">${txt(record.title)}</a></h4>
      <p>${label(row.note)}</p>
      <details>
        <summary>${t("Task and outcome", "任务与结果")} · ${label(data.status[row.status])}</summary>
        <p>${txt(record.summary)}</p>${scope}
        <small>${txt(row.apps)} · ${txt(source.date)}${credit}</small>
      </details>
      <div class="rt-sources">${watch}${alternate(row)}
        <a ${original(source.url)}>${txt(source.platform)} · ${txt(source.credit)} ↗</a>
        ${reference}<a class="rt-id" href="${link}">${row.id}</a>
      </div>
    </article>`;
  }

  function visible(row) {
    if (state.medium === "x" && !row.xVideo) return false;
    if (state.medium === "video" && !row.watch && !row.xclip) return false;
    if (state.result && state.result !== (row.comparison ? "comparison" : "match")) return false;
    if (state.track && row.track !== state.track) return false;
    return !state.evidence || (state.evidence === "visual" ? visual(row) : row.basis === state.evidence);
  }

  function results() {
    for (const key of fields) $(key).value = state[key];
    for (const button of $("skills").children) {
      button.setAttribute("aria-pressed", String(state.skill === button.dataset.skill));
    }
    const focused = state.skill === "focus";
    $("focus").setAttribute("aria-pressed", String(focused));
    const selected = groups.filter(([key]) => focused ? focusSkills.includes(key) : !state.skill || key === state.skill)
      .map(([key, group]) => [key, group, group.entries.filter(visible)]);
    const rows = selected.flatMap(([, , entries]) => entries);
    const count = hits(rows).length;
    $("total").textContent = t(`${rows.length} tasks · ${count} matches · ${rows.length - count} comparisons`,
      `共 ${rows.length} 条 · 符合条件 ${count} 条 · 对照 ${rows.length - count} 条`);
    if (state.medium === "x" && rows.length) {
      const posts = xPosts(rows);
      $("total").textContent += t(` · ${posts} X video ${posts === 1 ? "post" : "posts"}`, ` · ${posts} 个 X 视频帖`);
    }
    $("evidence-list").innerHTML = selected.map(([key, group, entries]) => {
      if (!state.skill && !entries.length) return "";
      const all = hits(group.entries).length;
      const gap = !all ? `<p class="rt-gap">${t("No match for this rule yet. See how close the comparisons come.", "本次未找到符合条件的记录，可以对照看还差哪一步。")}</p>` : "";
      return `<section class="rt-group" id="skill-${key}">
        <div class="rt-line">
          <h3>${label(group.label)}</h3>
          <a class="text" href="#inspect">${t("Filters", "返回筛选")} ↑</a>
        </div>
        <p class="rt-finding">${label(group.finding)}</p>
        <p class="rt-probe"><b>${t("What counts", "判断条件")}</b> ${label(group.rule)}</p>
        <p class="rt-probe"><b>${t("How to test", "复测方法")}</b> ${label(group.probe)}</p>
        ${gap}<div class="rt-cards">${entries.map(card).join("")}</div>
      </section>`;
    }).join("");
    if (!rows.length) {
      $("evidence-list").insertAdjacentHTML("beforeend", `<div class="rt-empty">
        <p>${t("No tasks meet this combination of filters.", "这组筛选条件下没有记录。")}</p>
        <button class="primary" id="expand">${state.skill ? t("Include all comparisons", "查看所选能力及全部对照") : t("Show all reviews", "查看全部复核")}</button></div>`);
    }
  }

  function update(changes, jump = false) {
    if (location.protocol === "file:") state = {...state, ...changes};
    else {
      history.pushState(null, "", url(changes) + (changes.story ? "#walk" : ""));
      state = read();
    }
    if (changes.story) return walkthrough();
    if (changes.lang) heading();
    results();
    if (jump) $("inspect").scrollIntoView();
  }

  $("language").onclick = () => update({lang: t("zh", "en")});
  $("clips").onclick = event => {
    const story = event.target.closest("[data-story]")?.dataset.story;
    if (story && story !== state.story) update({story});
  };
  $("theme").onclick = () => {
    dark = !dark;
    theme();
    try { localStorage.setItem("awesome-skydive-theme", dark ? "dark" : "light"); } catch { /* Private browsing */ }
  };
  $("skills").onclick = event => {
    const key = event.target.closest("[data-skill]")?.dataset.skill;
    if (key) update({skill: state.skill === key ? "" : key});
  };
  $("focus").onclick = () => update({skill: state.skill === "focus" ? "" : "focus"});
  for (const key of fields) $(key).onchange = () => update({[key]: $(key).value});
  $("reset").onclick = () => update({skill: "", ...clear});
  $("evidence-list").onclick = event => {
    if (event.target.id === "expand") update(clear, true);
  };
  window.addEventListener("popstate", () => {
    const previous = state;
    state = read();
    if (previous.lang !== state.lang) heading();
    else if (previous.story !== state.story) walkthrough();
    results();
  });
  heading();
  results();
  if (!location.hash) {
    if (state.skill || fields.some(key => state[key])) $("inspect").scrollIntoView();
    else if (state.story) $("walk").scrollIntoView();
  }
})();
