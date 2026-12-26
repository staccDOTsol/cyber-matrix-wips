(function () {
  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  Promise.all([
    fetch("../../data/intake_status.json").then((r) => r.json()),
    fetch("../../data/hf_10x10.json").then((r) => r.json()),
    fetch("../../data/ku_11x10.json").then((r) => r.json()),
  ])
    .then(([st, hf, ku]) => {
      const cov = st.coverage;
      const totNeeded = cov.hf_not2_total + cov.ku_non2_total;
      const totCov = cov.hf_not2_covered + cov.ku_non2_covered;
      const pct = totNeeded ? ((totCov / totNeeded) * 100).toFixed(0) : "0";

      document.getElementById("heroPct").innerHTML = `${pct}<span>%</span>`;
      document.getElementById("heroBar").style.width = `${pct}%`;
      document.getElementById("heroStats").innerHTML =
        `<span class="stat-chip"><strong>${cov.hf_not2_covered}/${cov.hf_not2_total}</strong> HxF not-yet-2</span>` +
        `<span class="stat-chip"><strong>${cov.ku_non2_covered}/${cov.ku_non2_total}</strong> K..U non-2</span>` +
        `<span class="stat-chip"><strong>+${st.promoted_cells.length}</strong> promoted</span>` +
        `<span class="stat-chip"><strong>-${st.dropped_cells.length}</strong> dropped</span>` +
        `<span class="stat-chip"><strong>${st.deferred_error_count}</strong> deferred err</span>`;

      document.getElementById("totalRowsPill").textContent = `${st.total_cyber_rows} CYBER-2026 rows`;
      document.getElementById("revRangePill").textContent = `${st.baseline_rev} -> ${st.gist_sha_short}`;
      document.getElementById("deltaPill").textContent = `${st.baseline_rev} -> ${st.gist_sha_short}`;
      document.getElementById("pulseDisclosure").textContent =
        `Sanitized public fields (${st.intake_source}) | Synced ${st.synced_at} | Zero internal paths or secrets`;

      const barDefs = [
        ["H x F Not-Yet-2 Gap Tasks", cov.hf_not2_covered, cov.hf_not2_total],
        ["H x F WIP Specs", cov.hf_wip_covered, cov.hf_wip_total],
        ["K..U Expanded All Cells", cov.ku_all_covered, cov.ku_all_total],
        ["K..U Non-2 Targets", cov.ku_non2_covered, cov.ku_non2_total],
      ];
      document.getElementById("coverageBars").innerHTML = barDefs
        .map(([label, done, total]) => {
          const w = total ? ((done / total) * 100).toFixed(1) : 0;
          return `<div><div class="cov-row-top"><span>${esc(label)}</span><b>${done}/${total} (${w}%)</b></div><div class="cov-track"><div class="cov-fill" style="width:${w}%"></div></div></div>`;
        })
        .join("");

      const sc = st.status_counts || {};
      const totalSt = Object.values(sc).reduce((a, b) => a + b, 0) || 1;
      const segs = ["queued", "new", "deferred"];
      document.getElementById("statusStack").innerHTML = segs
        .map((k) => {
          const v = sc[k] || 0;
          return `<div class="stack-seg ${k}" style="width:${((v / totalSt) * 100).toFixed(2)}%" title="${k}: ${v}"></div>`;
        })
        .join("");
      document.getElementById("statusLegend").innerHTML = segs
        .map((k) => `<span class="stat-chip"><strong>${sc[k] || 0}</strong> ${k}</span>`)
        .join("");

      document.getElementById("promotedCount").textContent = st.promoted_cells.length;
      document.getElementById("promotedChips").innerHTML = st.promoted_cells
        .map((c) => `<a class="cell-link promoted" href="../dashboard/?cell=${encodeURIComponent(c)}">&uarr; ${esc(c)}</a>`)
        .join("");
      document.getElementById("droppedCount").textContent = st.dropped_cells.length;
      document.getElementById("droppedChips").innerHTML = st.dropped_cells
        .map((c) => `<a class="cell-link dropped" href="../dashboard/?cell=${encodeURIComponent(c)}">&darr; ${esc(c)}</a>`)
        .join("");

      document.getElementById("errCountPill").textContent = `${st.deferred_error_count} rows`;
      document.getElementById("errTableBody").innerHTML = st.deferred_errors
        .map((er) => {
          const chips = (er.error_codes || []).map((x) => `<span class="err-chip">${esc(x)}</span>`).join("");
          return (
            `<tr>` +
            `<td class="mono">${esc(er.key)}</td>` +
            `<td class="mono"><a class="pill" href="../dashboard/?cell=${encodeURIComponent(er.cell)}">${esc(er.cell)}</a></td>` +
            `<td>${esc(er.task_type)}</td>` +
            `<td><span class="pill red mono">${esc(er.status)}</span></td>` +
            `<td class="mono">${esc(er.source_rev)}</td>` +
            `<td>${chips}</td>` +
            `</tr>`
          );
        })
        .join("");

      window.CMWLiveGist.renderGistWatch(document.getElementById("gistWatch"), st.gist_sha, (info, btn) => {
        btn.disabled = true;
        btn.textContent = `Checking ${info.shortSha}...`;
        window.CMWLiveGist.fetchLiveOverlay(info)
          .then((ov) => {
            const hfDiff = hf.cells.filter((c) => ov.hf[c.cell] && ov.hf[c.cell].score !== c.score).map((c) => c.cell);
            const kuDiff = ku.cells.filter((c) => ov.ku[c.cell] !== undefined && ov.ku[c.cell] !== c.score).map((c) => c.cell);
            const bar = document.getElementById("liveDiffBar");
            bar.classList.remove("hidden");
            bar.innerHTML =
              `<span><strong>Live gist ${esc(ov.sha)}</strong> vs snapshot ${esc(st.gist_sha_short)}: ` +
              `HxF changed [${esc(hfDiff.join(", ") || "none")}] &middot; K..U changed [${esc(kuDiff.join(", ") || "none")}]</span>` +
              `<button type="button" onclick="location.href='../dashboard/'">Open Matrix</button>`;
            btn.textContent = `Compared ${ov.sha}`;
          })
          .catch(() => {
            btn.disabled = false;
            btn.textContent = `Retry ${info.shortSha}`;
          });
      });
    })
    .catch((err) => {
      document.getElementById("coverageBars").textContent = `Failed to load intake status: ${err.message}`;
    });
})();
