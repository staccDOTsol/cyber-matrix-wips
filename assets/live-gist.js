/* Non-blocking GitHub Gist HEAD watcher with 60s sessionStorage cache and live CSV diff parser */
(function () {
  const GIST_ID = "6bc859e24401e5973961f4e51ff5cbc6";
  const CACHE_KEY = "cmw_gist_head_v1";
  const CACHE_TTL_MS = 60 * 1000;

  function parseCsv(text) {
    const rows = [];
    let row = [];
    let field = "";
    let inQuotes = false;
    for (let i = 0; i < text.length; i++) {
      const ch = text[i];
      if (inQuotes) {
        if (ch === '"') {
          if (text[i + 1] === '"') {
            field += '"';
            i++;
          } else {
            inQuotes = false;
          }
        } else {
          field += ch;
        }
      } else if (ch === '"') {
        inQuotes = true;
      } else if (ch === ",") {
        row.push(field);
        field = "";
      } else if (ch === "\n") {
        row.push(field);
        if (row.length > 1 || row[0] !== "") rows.push(row);
        row = [];
        field = "";
      } else if (ch !== "\r") {
        field += ch;
      }
    }
    if (field !== "" || row.length) {
      row.push(field);
      rows.push(row);
    }
    if (!rows.length) return [];
    const header = rows[0].map((h) => h.trim());
    return rows.slice(1).map((r) => {
      const obj = {};
      for (let j = 0; j < header.length; j++) obj[header[j]] = r[j] || "";
      return obj;
    });
  }

  async function fetchGistHead() {
    try {
      const raw = sessionStorage.getItem(CACHE_KEY);
      if (raw) {
        const cached = JSON.parse(raw);
        if (Date.now() - cached.ts < CACHE_TTL_MS) return cached.data;
      }
    } catch (_) {}

    const res = await fetch(`https://api.github.com/gists/${GIST_ID}`, {
      cache: "no-store",
      headers: { Accept: "application/vnd.github+json" },
    });
    if (res.status === 403 || res.status === 429) {
      return { throttled: true, status: res.status };
    }
    if (!res.ok) {
      return { error: true, status: res.status };
    }
    const meta = await res.json();
    const sha = (meta.history && meta.history[0] && meta.history[0].version) || "";
    const out = {
      sha,
      shortSha: sha.slice(0, 8),
      updatedAt: meta.updated_at || "",
      cubeRawUrl: (meta.files && meta.files["z-capability-cube-openai.csv"] && meta.files["z-capability-cube-openai.csv"].raw_url) || "",
      axesRawUrl: (meta.files && meta.files["capability-axes-openai.csv"] && meta.files["capability-axes-openai.csv"].raw_url) || "",
    };
    try {
      sessionStorage.setItem(CACHE_KEY, JSON.stringify({ ts: Date.now(), data: out }));
    } catch (_) {}
    return out;
  }

  async function fetchLiveOverlay(liveInfo) {
    const [cubeRes, axesRes] = await Promise.all([
      fetch(liveInfo.cubeRawUrl, { cache: "no-store" }),
      fetch(liveInfo.axesRawUrl, { cache: "no-store" }),
    ]);
    if (!cubeRes.ok || !axesRes.ok) throw new Error("Raw gist CSV fetch failed");
    const [cubeText, axesText] = await Promise.all([cubeRes.text(), axesRes.text()]);
    const cubeRows = parseCsv(cubeText);
    const axesRows = parseCsv(axesText);

    const hf = {};
    for (const r of cubeRows) {
      const cell = `${r.hope_id.trim()}-${r.fear_id.trim()}`;
      const v = Number(r.conjunction_relevance);
      const cid = r.capability_id.trim();
      if (!hf[cell]) hf[cell] = { score: -1, cap2: [], cap1: [], cap0: 0 };
      if (v > hf[cell].score) hf[cell].score = v;
      if (v === 2) hf[cell].cap2.push(cid);
      else if (v === 1) hf[cell].cap1.push(cid);
      else hf[cell].cap0 += 1;
    }

    const ku = {};
    const cols = ["H1", "H2", "H3", "H4", "H5", "F1", "F2", "F3", "F4", "F5"];
    for (const r of axesRows) {
      const cid = r.capability_id.trim();
      if ("KLMNOPQRSTU".includes(cid) && cid.length === 1) {
        for (const col of cols) ku[`${cid}-${col}`] = Number(r[col]);
      }
    }
    return { sha: liveInfo.shortSha, updatedAt: liveInfo.updatedAt, hf, ku };
  }

  function renderGistWatch(container, bundledSha, onLoadLive) {
    if (!container) return;
    const bShort = (bundledSha || "").slice(0, 8);
    container.innerHTML = `<span class="pill mono" id="gistShaPill" title="Bundled snapshot revision">gist ${bShort}</span><span id="liveSlot"></span>`;
    fetchGistHead()
      .then((info) => {
        const slot = container.querySelector("#liveSlot");
        if (!slot) return;
        if (info.throttled) {
          slot.innerHTML = `<span class="pill mono" title="GitHub unauthenticated API rate limit reached (60/hr)">api throttled</span>`;
          return;
        }
        if (info.error || !info.shortSha) return;
        if (info.shortSha === bShort) {
          slot.innerHTML = `<span class="pill emerald mono" title="Snapshot matches live gist HEAD">HEAD synced</span>`;
        } else {
          const btn = document.createElement("button");
          btn.className = "live-banner-btn";
          btn.type = "button";
          btn.textContent = `New gist commit ${info.shortSha} live`;
          btn.title = `Click to diff and overlay ${info.shortSha} (${info.updatedAt})`;
          btn.addEventListener("click", () => {
            if (typeof onLoadLive === "function") onLoadLive(info, btn);
          });
          slot.appendChild(btn);
        }
      })
      .catch(() => {});
  }

  window.CMWLiveGist = { GIST_ID, fetchGistHead, fetchLiveOverlay, renderGistWatch };
})();
