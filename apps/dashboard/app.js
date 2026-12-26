(function () {
  const REPO_BLOB = "https://github.com/staccDOTsol/cyber-matrix-wips/blob/main/";
  const HF_FILTERS = [
    ["all", "All"],
    ["score2", "Score 2"],
    ["willbe2", "Will-be-2"],
    ["og5x5", "OG 5x5"],
    ["inferred", "Inferred"],
    ["deferred", "Deferred"],
  ];
  const KU_FILTERS = [
    ["all", "All"],
    ["score2", "Score 2"],
    ["score1", "Score 1"],
    ["score0", "Score 0"],
    ["ownerlocal", "Owner-Local"],
  ];

  const state = {
    grid: "hf",
    filter: "all",
    hf: null,
    ku: null,
    aj: null,
    intake: null,
    selectedCell: null,
    liveOverlay: null,
    showingLive: false,
  };

  const els = {
    heroLabel: document.getElementById("heroLabel"),
    heroNum: document.getElementById("heroNum"),
    heroBar: document.getElementById("heroBar"),
    heroStats: document.getElementById("heroStats"),
    tabHf: document.getElementById("tabHf"),
    tabKu: document.getElementById("tabKu"),
    filterBar: document.getElementById("filterBar"),
    ajBadge: document.getElementById("ajBadge"),
    shownCount: document.getElementById("shownCount"),
    grid: document.getElementById("heatmapGrid"),
    tip: document.getElementById("hoverTip"),
    backdrop: document.getElementById("drawerBackdrop"),
    drawer: document.getElementById("detailDrawer"),
    dEyebrow: document.getElementById("dEyebrow"),
    dTitle: document.getElementById("dTitle"),
    dBody: document.getElementById("dBody"),
    openSpecCta: document.getElementById("openSpecCta"),
    dDisclosure: document.getElementById("dDisclosure"),
    copyJsonBtn: document.getElementById("copyJsonBtn"),
    closeDrawerBtn: document.getElementById("closeDrawerBtn"),
    liveDiffBar: document.getElementById("liveDiffBar"),
    gistWatch: document.getElementById("gistWatch"),
  };

  function effectiveHfScore(cell) {
    if (state.showingLive && state.liveOverlay && state.liveOverlay.hf[cell.cell]) {
      return state.liveOverlay.hf[cell.cell].score;
    }
    return cell.score;
  }

  function effectiveKuScore(cell) {
    if (state.showingLive && state.liveOverlay && state.liveOverlay.ku[cell.cell] !== undefined) {
      return state.liveOverlay.ku[cell.cell];
    }
    return cell.score;
  }

  function matchesFilter(cell) {
    const f = state.filter;
    if (f === "all") return true;
    if (state.grid === "hf") {
      const sc = effectiveHfScore(cell);
      if (f === "score2") return sc === 2;
      if (f === "willbe2") return sc === 1;
      if (f === "og5x5") return cell.quadrant === "og_5x5";
      if (f === "inferred") return cell.quadrant !== "og_5x5";
      if (f === "deferred") return cell.status === "deferred";
      return true;
    }
    const sc = effectiveKuScore(cell);
    if (f === "score2") return sc === 2;
    if (f === "score1") return sc === 1;
    if (f === "score0") return sc === 0;
    if (f === "ownerlocal") return cell.owner_local_only;
    return true;
  }

  function renderHero() {
    if (state.grid === "hf") {
      const cells = state.hf.cells;
      const s2 = cells.filter((c) => effectiveHfScore(c) === 2).length;
      const s1 = cells.filter((c) => effectiveHfScore(c) === 1).length;
      const tot = cells.length;
      const pct = ((s2 / tot) * 100).toFixed(1);
      els.heroLabel.textContent = state.showingLive
        ? `H x F Live (${state.liveOverlay.sha}) Direct 2s`
        : "H x F Composite Direct 2s";
      els.heroNum.innerHTML = `${s2}<span>/${tot}</span>`;
      els.heroBar.style.width = `${pct}%`;
      const hc = state.hf.counts;
      const defErr = state.intake ? state.intake.deferred_error_count : 0;
      els.heroStats.innerHTML =
        `<span class="stat-chip"><strong>${s1}</strong> will-be-2</span>` +
        `<span class="stat-chip"><strong>+${hc.promoted}</strong> promoted</span>` +
        `<span class="stat-chip"><strong>-${hc.dropped}</strong> dropped</span>` +
        `<span class="stat-chip"><strong>${hc.deferred_cells}</strong> deferred (${defErr} err)</span>` +
        `<span class="stat-chip"><strong>${tot}</strong> WIP specs</span>`;
    } else {
      const cells = state.ku.cells;
      const s2 = cells.filter((c) => effectiveKuScore(c) === 2).length;
      const s1 = cells.filter((c) => effectiveKuScore(c) === 1).length;
      const s0 = cells.filter((c) => effectiveKuScore(c) === 0).length;
      const tot = cells.length;
      const pct = ((s2 / tot) * 100).toFixed(1);
      els.heroLabel.textContent = state.showingLive
        ? `K..U Live (${state.liveOverlay.sha}) Direct 2s`
        : "K..U Expanded Direct 2s";
      els.heroNum.innerHTML = `${s2}<span>/${tot}</span>`;
      els.heroBar.style.width = `${pct}%`;
      els.heroStats.innerHTML =
        `<span class="stat-chip"><strong>${s1}</strong> score-1</span>` +
        `<span class="stat-chip"><strong>${s0}</strong> score-0</span>` +
        `<span class="stat-chip"><strong>${state.ku.counts.owner_local_score_2}</strong> owner-local 2s</span>` +
        `<span class="stat-chip"><strong>${tot}</strong> WIP specs</span>`;
    }
  }

  function renderFilters() {
    const list = state.grid === "hf" ? HF_FILTERS : KU_FILTERS;
    els.filterBar.innerHTML = "";
    for (const [key, label] of list) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "filter-pill" + (state.filter === key ? " active" : "");
      btn.textContent = label;
      btn.addEventListener("click", () => {
        state.filter = key;
        renderFilters();
        renderGrid();
      });
      els.filterBar.appendChild(btn);
    }
  }

  function renderGrid() {
    els.grid.innerHTML = "";
    let shown = 0;

    if (state.grid === "hf") {
      els.grid.style.gridTemplateColumns = "116px repeat(10, minmax(56px, 1fr))";
      const corner = document.createElement("div");
      corner.className = "hm-hdr";
      corner.innerHTML = `<span>H \\ F</span><small>10x10</small>`;
      els.grid.appendChild(corner);

      for (const f of state.hf.fears) {
        const hdr = document.createElement("div");
        hdr.className = "hm-hdr" + (f.basis === "inferred" ? " inferred" : "");
        hdr.innerHTML = `<span>${f.id}</span><small title="${f.label}">${f.label.split(" ")[0]}</small>`;
        els.grid.appendChild(hdr);
      }

      const byCell = {};
      for (const c of state.hf.cells) byCell[c.cell] = c;

      for (let hi = 0; hi < 10; hi++) {
        const h = state.hf.hopes[hi];
        const rh = document.createElement("div");
        rh.className = "hm-row-hdr" + (h.basis === "inferred" ? " inferred" : "");
        rh.innerHTML = `<span>${h.id}</span><small title="${h.label}">${h.label}</small>`;
        els.grid.appendChild(rh);

        for (let fi = 0; fi < 10; fi++) {
          const f = state.hf.fears[fi];
          const c = byCell[`${h.id}-${f.id}`];
          const sc = effectiveHfScore(c);
          const match = matchesFilter(c);
          if (match) shown++;
          const liveChanged = state.showingLive && state.liveOverlay && state.liveOverlay.hf[c.cell] && state.liveOverlay.hf[c.cell].score !== c.score;

          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = `hm-cell s${sc}`;
          if (!match) btn.classList.add("dim");
          if (fi === 5) btn.classList.add("div-left");
          if (hi === 5) btn.classList.add("div-top");
          if (c.rev_delta === "promoted") btn.classList.add("delta-promoted");
          if (c.rev_delta === "dropped") btn.classList.add("delta-dropped");
          if (c.status === "deferred") btn.classList.add("is-deferred");
          if (liveChanged) btn.classList.add("live-changed");
          if (state.selectedCell === c.cell) btn.classList.add("selected");

          let tl = "";
          if (c.rev_delta === "promoted") tl = `<span class="hm-badge-tl up">&uarr;</span>`;
          else if (c.rev_delta === "dropped") tl = `<span class="hm-badge-tl dn">&darr;</span>`;
          let tr = "";
          if (c.status === "deferred") tr = `<span class="hm-badge-tr err">!</span>`;

          const capInfo = sc === 2 ? `${c.score_2_count}d` : `${c.score_1_count}p`;
          btn.innerHTML = `${tl}${tr}<span class="hm-score">${sc}</span><span class="hm-sub">${capInfo}</span>`;
          btn.addEventListener("mouseenter", (e) => showTip(e, c, sc, "hf"));
          btn.addEventListener("mousemove", moveTip);
          btn.addEventListener("mouseleave", hideTip);
          btn.addEventListener("click", () => openDrawer(c.cell, "hf"));
          els.grid.appendChild(btn);
        }
      }
    } else {
      els.grid.style.gridTemplateColumns = "154px repeat(10, minmax(52px, 1fr))";
      const corner = document.createElement("div");
      corner.className = "hm-hdr";
      corner.innerHTML = `<span>K..U</span><small>11x10</small>`;
      els.grid.appendChild(corner);

      for (const col of state.ku.axes) {
        const hdr = document.createElement("div");
        hdr.className = "hm-hdr";
        hdr.innerHTML = `<span>${col}</span><small>${col.startsWith("H") ? "hope" : "fear"}</small>`;
        els.grid.appendChild(hdr);
      }

      const byCell = {};
      for (const c of state.ku.cells) byCell[c.cell] = c;

      for (const row of state.ku.rows_meta) {
        const rh = document.createElement("div");
        rh.className = "hm-row-hdr";
        rh.innerHTML = `<span>${row.capability_id} (${row.score_2}/${row.score_1}/${row.score_0})</span><small title="${row.name}">${row.name}</small>`;
        els.grid.appendChild(rh);

        for (let ai = 0; ai < state.ku.axes.length; ai++) {
          const col = state.ku.axes[ai];
          const c = byCell[`${row.capability_id}-${col}`];
          const sc = effectiveKuScore(c);
          const match = matchesFilter(c);
          if (match) shown++;
          const liveChanged = state.showingLive && state.liveOverlay && state.liveOverlay.ku[c.cell] !== undefined && state.liveOverlay.ku[c.cell] !== c.score;

          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = `hm-cell s${sc}`;
          if (!match) btn.classList.add("dim");
          if (ai === 5) btn.classList.add("div-left");
          if (liveChanged) btn.classList.add("live-changed");
          if (state.selectedCell === c.cell) btn.classList.add("selected");

          const tr = c.owner_local_only ? `<span class="hm-badge-tr ol">L</span>` : "";
          btn.innerHTML = `${tr}<span class="hm-score">${sc}</span><span class="hm-sub">${c.axis_id}</span>`;
          btn.addEventListener("mouseenter", (e) => showTip(e, c, sc, "ku"));
          btn.addEventListener("mousemove", moveTip);
          btn.addEventListener("mouseleave", hideTip);
          btn.addEventListener("click", () => openDrawer(c.cell, "ku"));
          els.grid.appendChild(btn);
        }
      }
    }
    els.shownCount.textContent = `${shown} shown`;
  }

  function showTip(e, c, sc, grid) {
    if (grid === "hf") {
      els.tip.innerHTML =
        `<strong>${c.cell} &middot; ${sc}/2</strong>` +
        `<div class="tip-meta">${c.hope_label} x ${c.fear_label}</div>` +
        `<div class="tip-meta">${c.quadrant_label} &middot; ${c.status}</div>`;
    } else {
      els.tip.innerHTML =
        `<strong>${c.cell} &middot; ${sc}/2</strong>` +
        `<div class="tip-meta">${c.capability_name}</div>` +
        `<div class="tip-meta">${c.axis_label}${c.owner_local_only ? " &middot; owner-local" : ""}</div>`;
    }
    els.tip.classList.remove("hidden");
    moveTip(e);
  }

  function moveTip(e) {
    const x = Math.min(window.innerWidth - 250, e.clientX + 14);
    const y = Math.min(window.innerHeight - 90, e.clientY + 14);
    els.tip.style.left = `${x}px`;
    els.tip.style.top = `${y}px`;
  }

  function hideTip() { els.tip.classList.add("hidden"); }

  function esc(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function openDrawer(cellId, grid) {
    const list = grid === "hf" ? state.hf.cells : state.ku.cells;
    const c = list.find((x) => x.cell === cellId);
    if (!c) return;
    state.selectedCell = cellId;
    const sc = grid === "hf" ? effectiveHfScore(c) : effectiveKuScore(c);
    const scClass = sc === 2 ? "emerald" : sc === 1 ? "amber" : "";
    const stClass = c.status === "deferred" ? "red" : "amber";

    els.dEyebrow.textContent = grid === "hf" ? `H x F Cell · ${c.quadrant_label}` : `K..U Expanded · ${c.axis_role}`;
    els.dTitle.textContent = c.cell;
    els.openSpecCta.href = `${REPO_BLOB}${c.wip_path}/README.md`;
    els.copyJsonBtn.onclick = () => {
      navigator.clipboard.writeText(JSON.stringify(c, null, 2)).then(() => {
        els.copyJsonBtn.textContent = "copied";
        setTimeout(() => (els.copyJsonBtn.textContent = "copy json"), 1200);
      });
    };

    const refsHtml = (c.public_refs || []).length
      ? c.public_refs.map((u) => `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(u)}</a>`).join("")
      : `<span class="d-txt" style="color:var(--dim)">None attached yet in intake metadata.</span>`;

    const keysHtml = (c.linked_keys || [])
      .map((k) => `<span class="pill mono">${esc(k)}</span>`)
      .join("");

    if (grid === "hf") {
      let errHtml = "";
      if (c.deferred_errors && c.deferred_errors.length) {
        const rows = c.deferred_errors
          .map((er) => `<div style="font-family:var(--mono);font-size:11px;margin-top:4px;"><strong>${esc(er.key)}</strong> (${esc(er.status)}): ${esc(er.error_codes.join("; "))}</div>`)
          .join("");
        errHtml = `<div class="d-block err-block"><div class="d-lbl" style="color:#fca5a5;">Deferred Delivery Errors (${c.deferred_errors.length})</div>${rows}</div>`;
      }
      const deltaBadge =
        c.rev_delta === "promoted"
          ? `<span class="pill cyan mono">&uarr; 1&rarr;2 promoted</span>`
          : c.rev_delta === "dropped"
          ? `<span class="pill rose mono">&darr; 2&rarr;1 dropped</span>`
          : "";

      els.dBody.innerHTML =
        `<div class="stat-row">` +
        `<span class="pill ${scClass} mono">score ${sc}/2 (${esc(c.tier)})</span>` +
        `<span class="pill ${stClass} mono">${esc(c.status)}</span>` +
        `<span class="pill mono">${esc(c.basis)}</span>` +
        deltaBadge +
        `</div>` +
        `<div class="d-kpis">` +
        `<div class="d-kpi"><b>${c.score_2_count}</b><span>direct</span></div>` +
        `<div class="d-kpi"><b>${c.score_1_count}</b><span>partial</span></div>` +
        `<div class="d-kpi"><b>${c.linked_keys.length}</b><span>keys</span></div>` +
        `<div class="d-kpi"><b>${c.public_refs.length}</b><span>refs</span></div>` +
        `</div>` +
        errHtml +
        `<div class="d-block"><div class="d-lbl">Deliverable</div><div class="d-txt">${esc(c.deliverable)}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Eclipse Bar</div><div class="d-txt">${esc(c.eclipse_bar)}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Capability Anchors</div><div class="d-txt" style="font-family:var(--mono);font-size:11.5px;">Direct: ${esc((c.cap_ids_score_2 || []).slice(0, 18).join(", ") || "none")}<br/>Partial: ${esc((c.cap_ids_score_1_sample || []).join(", ") || "none")}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Linked Intake Keys</div><div class="stat-row">${keysHtml}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Public References</div><div class="d-list">${refsHtml}</div></div>`;
      els.dDisclosure.textContent = `Status: ${c.status} (intake: ${c.intake_status}) | Dual-use defensive & authorized eval tracking (no exploit code) | WIP spec only, not shipped/verified`;
    } else {
      const olBadge = c.owner_local_only ? `<span class="pill mono">owner-local only</span>` : `<span class="pill mono">public/mixed</span>`;
      els.dBody.innerHTML =
        `<div class="stat-row">` +
        `<span class="pill ${scClass} mono">score ${sc}/2 (${esc(c.tier)})</span>` +
        `<span class="pill ${stClass} mono">${esc(c.status)}</span>` +
        olBadge +
        `</div>` +
        `<div class="d-block"><div class="d-lbl">${esc(c.capability_name)} x ${esc(c.axis_label)}</div><div class="d-txt">${esc(c.row_baseline)}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Axis Target</div><div class="d-txt">${esc(c.axis_target)}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Eclipse Bar</div><div class="d-txt">${esc(c.eclipse_bar)}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Linked Intake Keys</div><div class="stat-row">${keysHtml}</div></div>` +
        `<div class="d-block"><div class="d-lbl">Public References</div><div class="d-list">${refsHtml}</div></div>`;
      els.dDisclosure.textContent = `Status: ${c.status} (intake: ${c.intake_status}) | ${c.owner_local_only ? "Owner-local baseline (not externally reproducible yet)" : "Dual-use defensive & authorized eval tracking (no exploit code)"} | WIP spec only`;
    }

    els.backdrop.classList.remove("hidden");
    els.drawer.classList.remove("hidden");
    renderGrid();
  }

  function closeDrawer() {
    state.selectedCell = null;
    els.backdrop.classList.add("hidden");
    els.drawer.classList.add("hidden");
    renderGrid();
  }

  function switchGrid(g) {
    state.grid = g;
    state.filter = "all";
    els.tabHf.classList.toggle("active", g === "hf");
    els.tabKu.classList.toggle("active", g === "ku");
    closeDrawer();
    renderHero();
    renderFilters();
    renderGrid();
  }

  function handleLoadLive(info, btn) {
    btn.disabled = true;
    btn.textContent = `Loading ${info.shortSha}...`;
    window.CMWLiveGist.fetchLiveOverlay(info)
      .then((overlay) => {
        state.liveOverlay = overlay;
        state.showingLive = true;
        const hfChanges = state.hf.cells.filter((c) => overlay.hf[c.cell] && overlay.hf[c.cell].score !== c.score).map((c) => c.cell);
        const kuChanges = state.ku.cells.filter((c) => overlay.ku[c.cell] !== undefined && overlay.ku[c.cell] !== c.score).map((c) => c.cell);
        els.liveDiffBar.classList.remove("hidden");
        const summary = hfChanges.length || kuChanges.length
          ? `Changed cells: HxF [${hfChanges.join(", ") || "none"}] · K..U [${kuChanges.join(", ") || "none"}]`
          : "No score changes in matrix CSVs (prose-only gist commit).";
        els.liveDiffBar.innerHTML =
          `<span><strong>Live overlay ${overlay.sha}</strong> (${overlay.updatedAt}) &middot; ${esc(summary)}</span>` +
          `<button type="button" id="toggleSnapBtn">Switch to snapshot ${state.hf.gist_sha_short}</button>`;
        document.getElementById("toggleSnapBtn").addEventListener("click", () => {
          state.showingLive = !state.showingLive;
          document.getElementById("toggleSnapBtn").textContent = state.showingLive
            ? `Switch to snapshot ${state.hf.gist_sha_short}`
            : `Switch to live ${overlay.sha}`;
          renderHero();
          renderGrid();
        });
        btn.textContent = `Live ${overlay.sha} active`;
        renderHero();
        renderGrid();
      })
      .catch(() => {
        btn.disabled = false;
        btn.textContent = `Retry live ${info.shortSha}`;
      });
  }

  els.tabHf.addEventListener("click", () => switchGrid("hf"));
  els.tabKu.addEventListener("click", () => switchGrid("ku"));
  els.closeDrawerBtn.addEventListener("click", closeDrawer);
  els.backdrop.addEventListener("click", closeDrawer);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && state.selectedCell) closeDrawer();
  });

  Promise.all([
    fetch("../../data/hf_10x10.json").then((r) => r.json()),
    fetch("../../data/ku_11x10.json").then((r) => r.json()),
    fetch("../../data/aj_10x10_summary.json").then((r) => r.json()),
    fetch("../../data/intake_status.json").then((r) => r.json()),
  ])
    .then(([hf, ku, aj, intake]) => {
      state.hf = hf;
      state.ku = ku;
      state.aj = aj;
      state.intake = intake;
      els.ajBadge.textContent = `A..J ${aj.counts.score_2}/${aj.counts.score_1}/${aj.counts.score_0}`;

      const params = new URLSearchParams(location.search);
      const qTab = params.get("tab");
      const qCell = params.get("cell");
      const qFilter = params.get("filter");
      if (qTab === "ku") {
        state.grid = "ku";
        els.tabHf.classList.remove("active");
        els.tabKu.classList.add("active");
      }
      if (qFilter) state.filter = qFilter;

      renderHero();
      renderFilters();
      renderGrid();

      if (qCell) {
        const targetGrid = qCell.startsWith("H") ? "hf" : "ku";
        if (targetGrid !== state.grid) switchGrid(targetGrid);
        openDrawer(qCell, targetGrid);
      }

      window.CMWLiveGist.renderGistWatch(els.gistWatch, hf.gist_sha, handleLoadLive);
    })
    .catch((err) => {
      els.grid.textContent = `Failed to load data: ${err.message}`;
    });
})();
