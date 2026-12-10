/* Site behaviour: theme switch, mobile menu, copy buttons, TOC highlight.
   No dependencies, no network requests. */
(function () {
  "use strict";

  var root = document.documentElement;
  var STORAGE_KEY = "theme";
  var media = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

  function storedTheme() {
    try {
      var value = localStorage.getItem(STORAGE_KEY);
      return value === "dark" || value === "light" ? value : null;
    } catch (err) {
      return null;
    }
  }

  function isDark() {
    var set = root.getAttribute("data-theme");
    if (set) return set === "dark";
    return media ? media.matches : false;
  }

  /* ---- Theme toggle ---- */
  var themeToggle = document.getElementById("theme-toggle");
  if (themeToggle) {
    var syncLabel = function () {
      themeToggle.setAttribute("aria-label", isDark() ? "Switch to light mode" : "Switch to dark mode");
    };
    syncLabel();

    themeToggle.addEventListener("click", function () {
      var next = isDark() ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem(STORAGE_KEY, next); } catch (err) {}
      syncLabel();
    });

    if (media && media.addEventListener) {
      media.addEventListener("change", function () {
        if (!storedTheme()) syncLabel();
      });
    }
  }

  /* ---- Mobile navigation ---- */
  var navToggle = document.getElementById("nav-toggle");
  var nav = document.getElementById("site-nav");
  if (navToggle && nav) {
    var closeNav = function () {
      nav.classList.remove("is-open");
      navToggle.setAttribute("aria-expanded", "false");
      navToggle.setAttribute("aria-label", "Open menu");
    };

    navToggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      navToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeNav();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeNav();
    });
  }

  /* ---- Copy button on code blocks ---- */
  var blocks = document.querySelectorAll(".prose .highlight");
  Array.prototype.forEach.call(blocks, function (block) {
    var code = block.querySelector("code");
    if (!code) return;

    var button = document.createElement("button");
    button.type = "button";
    button.className = "copy-btn";
    button.textContent = "Copy";
    button.setAttribute("aria-label", "Copy code to clipboard");

    button.addEventListener("click", function () {
      var text = code.innerText;
      var done = function () {
        button.textContent = "Copied";
        window.setTimeout(function () { button.textContent = "Copy"; }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () {});
      } else {
        var area = document.createElement("textarea");
        area.value = text;
        area.setAttribute("readonly", "");
        area.style.position = "absolute";
        area.style.left = "-9999px";
        document.body.appendChild(area);
        area.select();
        try { document.execCommand("copy"); done(); } catch (err) {}
        document.body.removeChild(area);
      }
    });

    block.appendChild(button);
  });

  /* ---- Highlight the current section in the table of contents ---- */
  var tocLinks = document.querySelectorAll(".toc a[href^='#']");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    Array.prototype.forEach.call(tocLinks, function (link) {
      byId[decodeURIComponent(link.getAttribute("href").slice(1))] = link;
    });

    var headings = document.querySelectorAll(".prose h2[id], .prose h3[id]");
    var visible = {};

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          visible[entry.target.id] = entry.isIntersecting;
        });
        var active = null;
        Array.prototype.forEach.call(headings, function (heading) {
          if (!active && visible[heading.id]) active = heading.id;
        });
        Array.prototype.forEach.call(tocLinks, function (link) {
          link.classList.remove("is-active");
        });
        if (active && byId[active]) byId[active].classList.add("is-active");
      },
      { rootMargin: "-84px 0px -68% 0px", threshold: 0 }
    );

    Array.prototype.forEach.call(headings, function (heading) { observer.observe(heading); });
  }
})();
