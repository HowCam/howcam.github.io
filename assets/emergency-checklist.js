// 紧急检查单 · 逐步向导
(function () {
  "use strict";

  function setup(root) {
    if (!root || root.dataset.wizReady === "1") return;
    root.dataset.wizReady = "1";

    var steps = Array.prototype.slice.call(root.querySelectorAll(".wiz-step"));
    if (!steps.length) return;

    var byId = {};
    steps.forEach(function (step) {
      byId[step.dataset.step] = step;
    });

    var first = steps[0];
    var current = first;
    var trail = [];
    var progressEl = root.querySelector("[data-wiz-progress]");
    var trailEl = root.querySelector("[data-wiz-trail]");
    var fallbackEl = root.querySelector(".wiz-fallback");

    if (fallbackEl) fallbackEl.hidden = true;
    root.classList.add("is-ready");

    function titleOf(id) {
      var step = byId[id];
      return (step && step.dataset.title) || id;
    }

    function render(scroll) {
      steps.forEach(function (step) {
        var active = step === current;
        step.hidden = !active;
        step.classList.toggle("is-active", active);
      });

      if (progressEl) {
        progressEl.textContent = "STEP " + (trail.length + 1);
      }

      if (trailEl) {
        trailEl.textContent = trail.length
          ? trail.map(titleOf).join(" › ")
          : "按提示点选，页面自动跳到下一步";
      }

      if (scroll && typeof root.scrollIntoView === "function") {
        root.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }

    function go(nextId) {
      if (!byId[nextId]) return;
      trail.push(current.dataset.step);
      current = byId[nextId];
      render(true);
    }

    function back() {
      if (!trail.length) return;
      current = byId[trail.pop()] || first;
      render(true);
    }

    function restart() {
      trail = [];
      current = first;
      render(true);
    }

    root.addEventListener("click", function (event) {
      var target = event.target.closest("[data-next], [data-back], [data-restart]");
      if (!target || !root.contains(target)) return;
      event.preventDefault();

      if (target.hasAttribute("data-next")) {
        go(target.getAttribute("data-next"));
      } else if (target.hasAttribute("data-back")) {
        back();
      } else {
        restart();
      }
    });

    render(false);
  }

  function init() {
    document.querySelectorAll(".wiz").forEach(setup);
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(init);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
