/* BubbleWatch Progressive Enhancement Runtime: Responsive Navbar, Accessible Tabs, Sortable Tables */
(function () {
  "use strict";

  // Conditional Popover polyfill only if native Popover API is unavailable
  if (!Object.hasOwn(HTMLElement.prototype, "popover")) {
    import("https://unpkg.com/@oddbird/popover-polyfill@0.6.1/dist/popover.min.js").catch(() => {});
  }

  // 1. Responsive Single-Row Header / Popover Navigation
  function initHeaderNav() {
    const header = document.querySelector(".site-header");
    if (!header) return;
    const inner = header.querySelector(".header-inner");
    const menu = header.querySelector(".site-menu");
    if (!inner || !menu) return;

    let lastWidth = 0;
    function measure() {
      const wasWide = header.classList.contains("is-wide");
      const wasOpen = !wasWide && menu.matches(":popover-open, .\\:popover-open");
      header.classList.add("is-measuring", "is-wide");
      menu.removeAttribute("popover");
      const fits = inner.scrollWidth <= inner.clientWidth + 1;
      header.classList.toggle("is-wide", fits);
      if (!fits) {
        menu.setAttribute("popover", "auto");
        if (wasOpen && typeof menu.showPopover === "function") {
          try { menu.showPopover(); } catch (_) {}
        }
      }
      requestAnimationFrame(() => header.classList.remove("is-measuring"));
    }

    if (typeof ResizeObserver !== "undefined") {
      const ro = new ResizeObserver((entries) => {
        const w = entries[0]?.contentRect?.width ?? inner.clientWidth;
        if (!header.classList.contains("is-wide") && w <= lastWidth && lastWidth > 0) {
          return;
        }
        lastWidth = w;
        measure();
      });
      ro.observe(header);
      ro.observe(menu);
    }
    window.addEventListener("load", measure);
    measure();
  }

  // 2. Accessible Tablist with Arrow Keys, Scroll Cue, Hash Sync & Find-in-Page (`hidden="until-found"`)
  function initTabs() {
    document.querySelectorAll('[role="tablist"]').forEach((tablist) => {
      const tabs = Array.from(tablist.querySelectorAll('[role="tab"]'));
      const panels = tabs.map((t) => document.querySelector(`[role="tabpanel"][aria-labelledby="${t.id}"]`)).filter(Boolean);
      if (!tabs.length) return;

      function syncOverflow() {
        const hasRight = tablist.scrollLeft + tablist.clientWidth < tablist.scrollWidth - 4;
        tablist.classList.toggle("has-overflow-right", hasRight);
      }

      function activateTab(tab, shouldFocus = false, syncHash = false) {
        tabs.forEach((t, idx) => {
          const selected = t === tab;
          t.setAttribute("aria-selected", selected ? "true" : "false");
          t.setAttribute("tabindex", selected ? "0" : "-1");
          const p = panels[idx];
          if (p) {
            if (selected) {
              p.removeAttribute("hidden");
              p.setAttribute("tabindex", "0");
            } else {
              p.setAttribute("hidden", "until-found");
              p.removeAttribute("tabindex");
            }
          }
        });
        if (shouldFocus) {
          tab.focus();
        }
        tab.scrollIntoView({ block: "nearest", inline: "nearest" });
        if (syncHash && tab.id) {
          history.replaceState(null, "", `#${tab.id}`);
        }
        syncOverflow();
        window.dispatchEvent(new CustomEvent("bw:tabchange", { detail: { tabId: tab.id } }));
      }

      tabs.forEach((tab, idx) => {
        tab.addEventListener("click", () => activateTab(tab, false, true));
        tab.addEventListener("keydown", (e) => {
          let nextIdx = -1;
          if (e.key === "ArrowRight") nextIdx = (idx + 1) % tabs.length;
          else if (e.key === "ArrowLeft") nextIdx = (idx - 1 + tabs.length) % tabs.length;
          else if (e.key === "Home") nextIdx = 0;
          else if (e.key === "End") nextIdx = tabs.length - 1;
          if (nextIdx >= 0) {
            e.preventDefault();
            activateTab(tabs[nextIdx], true, true);
          }
        });
      });

      panels.forEach((panel, idx) => {
        panel.addEventListener("beforematch", () => {
          if (tabs[idx]) activateTab(tabs[idx], false, true);
        });
      });

      tablist.addEventListener("scroll", syncOverflow, { passive: true });
      window.addEventListener("resize", syncOverflow);

      const hashId = window.location.hash.slice(1);
      const fromHash = hashId ? tabs.find((t) => t.id === hashId) : null;
      const initial = fromHash || tabs.find((t) => t.getAttribute("aria-selected") === "true") || tabs[0];
      activateTab(initial, false, false);
    });
  }

  // 3. Accessible Sortable Tables (Invoker Commands + Click Fallback + Single Status Live Region)
  const collator = new Intl.Collator(undefined, { numeric: true, sensitivity: "base" });

  function initSortableTables() {
    document.querySelectorAll("table[data-sortable]").forEach((table) => {
      const tbody = table.tBodies[0];
      const headerRow = table.tHead?.rows[0];
      if (!tbody || !headerRow) return;

      const statusEl = document.getElementById(table.dataset.statusId || "") || (() => {
        const s = document.createElement("div");
        s.className = "visually-hidden";
        s.setAttribute("role", "status");
        table.parentElement?.appendChild(s);
        return s;
      })();

      function sortBy(button) {
        const th = button.closest("th");
        if (!th) return;
        const direction = th.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
        for (const h of headerRow.cells) h.removeAttribute("aria-sort");
        th.setAttribute("aria-sort", direction);

        const colIdx = th.cellIndex;
        const colType = th.dataset.type || "text";
        const factor = direction === "ascending" ? 1 : -1;

        const rows = Array.from(tbody.rows);
        const keyed = rows.map((row) => {
          const cell = row.cells[colIdx];
          const raw = cell?.dataset.value ?? cell?.textContent.trim() ?? "";
          const num = colType === "number" ? parseFloat(raw.replace(/[^0-9.\-]/g, "")) : NaN;
          return { row, raw, num };
        });

        keyed.sort((a, b) => {
          if (colType === "number") {
            const av = Number.isFinite(a.num) ? a.num : (factor > 0 ? Infinity : -Infinity);
            const bv = Number.isFinite(b.num) ? b.num : (factor > 0 ? Infinity : -Infinity);
            return factor * (av - bv);
          }
          return factor * collator.compare(a.raw, b.raw);
        });

        const applyOrder = () => {
          for (const item of keyed) {
            if (typeof tbody.moveBefore === "function") {
              tbody.moveBefore(item.row, null);
            } else {
              tbody.appendChild(item.row);
            }
          }
        };

        if (typeof table.startViewTransition === "function" && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
          table.startViewTransition(applyOrder);
        } else {
          applyOrder();
        }
        statusEl.textContent = `Sorted by ${button.textContent.trim()}, ${direction}, ${rows.length} rows`;
      }

      table.addEventListener("command", (event) => {
        if (event.command === "--sort" && event.source) {
          sortBy(event.source);
        }
      });

      if (!("commandForElement" in HTMLButtonElement.prototype)) {
        headerRow.querySelectorAll('button[command="--sort"]').forEach((btn) => {
          btn.addEventListener("click", () => sortBy(btn));
        });
      }
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initHeaderNav();
    initTabs();
    initSortableTables();
  });
})();
