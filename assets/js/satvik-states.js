/* Satvik Milk Farm: screen states shared by every page.
   - No internet: a banner says you are offline, keeps the page and cart, and says when you are back.
   - Search: the menu search box goes to the shop, which filters products and handles "no results"
     with a spelling suggestion and popular products.
   Everything here is progressive: if this file fails to load, the pages still work as before. */
(function () {
  "use strict";

  var STYLE_ID = "satvik-states-style";
  var CSS =
    ".satvik-net{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:560px;margin:0 auto;" +
    "padding:12px 16px;border-radius:10px;background:#393045;color:#fff;font:500 14px/1.45 Poppins,system-ui,sans-serif;" +
    "box-shadow:0 8px 24px rgba(0,0,0,.25);display:flex;gap:10px;align-items:flex-start}" +
    ".satvik-net[hidden]{display:none}.satvik-net.ok{background:#1b5e20}" +
    ".satvik-net b{display:block}.satvik-net .dot{flex:0 0 10px;height:10px;margin-top:5px;border-radius:50%;background:#f5b041;animation:satvikPulse 1.2s infinite}" +
    ".satvik-net.ok .dot{background:#a5d6a7;animation:none}" +
    "@keyframes satvikPulse{50%{opacity:.3}}@media (prefers-reduced-motion:reduce){.satvik-net .dot{animation:none}}" +
    ".satvik-search{margin:0 0 28px;padding:18px;border:1px solid #e5dfd3;border-radius:12px;background:#fffdf8}" +
    ".satvik-search form{display:flex;gap:8px;flex-wrap:wrap}" +
    ".satvik-search input{flex:1 1 220px;min-height:46px;padding:0 14px;border:1px solid #cfc6b6;border-radius:8px;font-size:16px;background:#fff}" +
    ".satvik-search button,.satvik-search .chip{min-height:44px;padding:0 16px;border:0;border-radius:8px;background:#4caf50;color:#fff;font-weight:600;cursor:pointer}" +
    ".satvik-search .chip{display:inline-flex;align-items:center;min-height:38px;margin:6px 6px 0 0;background:#eef6ee;color:#1b5e20;text-decoration:none}" +
    ".satvik-search .status{margin:12px 0 0;font-size:15px;color:#393045}" +
    ".satvik-search .status a{color:#1b5e20;font-weight:600;text-decoration:underline}" +
    ".satvik-search .empty h2{margin:14px 0 6px;font-size:20px}" +
    ".satvik-search .empty p{margin:0 0 6px}" +
    ".satvik-search button:focus-visible,.satvik-search .chip:focus-visible,.satvik-search input:focus-visible{outline:3px solid #1b5e20;outline-offset:2px}";

  function addStyles() {
    if (document.getElementById(STYLE_ID)) return;
    var style = document.createElement("style");
    style.id = STYLE_ID;
    style.textContent = CSS;
    document.head.appendChild(style);
  }

  /* ---------- No internet ---------- */
  var hideTimer = null;
  function netBanner() {
    var el = document.getElementById("satvik-net");
    if (el) return el;
    el = document.createElement("div");
    el.id = "satvik-net";
    el.className = "satvik-net";
    el.setAttribute("role", "status");
    el.setAttribute("aria-live", "polite");
    el.hidden = true;
    el.innerHTML = '<span class="dot" aria-hidden="true"></span><span class="txt"></span>';
    document.body.appendChild(el);
    return el;
  }

  function showOffline() {
    var el = netBanner();
    clearTimeout(hideTimer);
    el.classList.remove("ok");
    el.querySelector(".txt").innerHTML =
      "<b>You're offline</b>You can keep reading this page, and your cart is saved on this phone. Reconnecting…";
    el.hidden = false;
  }

  function showOnline() {
    var el = netBanner();
    if (el.hidden) return;
    el.classList.add("ok");
    el.querySelector(".txt").innerHTML = "<b>Back online</b>Everything works again.";
    clearTimeout(hideTimer);
    hideTimer = setTimeout(function () {
      el.hidden = true;
    }, 3500);
  }

  function bindNetwork() {
    window.addEventListener("offline", showOffline);
    window.addEventListener("online", showOnline);
    if (navigator.onLine === false) showOffline();
  }

  /* ---------- Search ---------- */
  var SYNONYMS = {
    doodh: "milk", dudh: "milk", milk: "milk", dahi: "curd", dahin: "curd", yogurt: "curd", yoghurt: "curd",
    chhaas: "chaas", chhash: "chaas", chas: "chaas", buttermilk: "chaas", chhach: "chaas",
    ghi: "ghee", desi: "gir", gaay: "cow", gai: "cow", bhains: "buffalo", bhens: "buffalo",
    khad: "vermicompost", compost: "vermicompost", fertiliser: "vermicompost", fertilizer: "vermicompost",
    gobar: "dung", gaumutra: "urine", dhoop: "sambrani", dhup: "sambrani", soya: "soy", cheese: "paneer"
  };
  var POPULAR = ["Gir cow milk", "Cow ghee", "Paneer", "Curd", "Chaas"];

  function norm(text) {
    return String(text || "")
      .toLowerCase()
      .replace(/[^a-z0-9\u0900-\u0aff ]+/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  function words(text) {
    return norm(text).split(" ").filter(function (w) {
      return w.length > 1;
    });
  }

  function distance(a, b) {
    if (a === b) return 0;
    var prev = [], cur, i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i];
      for (j = 1; j <= b.length; j++) {
        cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      }
      prev = cur;
    }
    return prev[b.length];
  }

  function canon(word) {
    return SYNONYMS[word] || word;
  }

  function wordMatches(q, nameWords) {
    q = canon(q);
    for (var i = 0; i < nameWords.length; i++) {
      var w = nameWords[i];
      if (w.indexOf(q) === 0 || (q.length > 3 && w.indexOf(q) !== -1)) return true;
    }
    return false;
  }

  function wireMenuSearch() {
    var forms = document.querySelectorAll(".offcanvas__search form, form.satvik-site-search");
    forms.forEach(function (form) {
      if (form.dataset.satvikSearch) return;
      form.dataset.satvikSearch = "1";
      form.setAttribute("action", "/shop.html");
      form.setAttribute("method", "get");
      form.setAttribute("role", "search");
      var input = form.querySelector("input");
      if (input) {
        input.name = "q";
        input.type = "search";
        input.required = true;
        input.setAttribute("aria-label", "Search products");
        input.placeholder = "Search milk, ghee, paneer…";
      }
      var button = form.querySelector("button");
      if (button) button.setAttribute("aria-label", "Search");
    });
  }

  function setupShopSearch() {
    var cards = [].slice.call(document.querySelectorAll(".bd-product__area .bd-product__item"));
    if (!cards.length) return;
    var items = cards.map(function (card) {
      var title = card.querySelector("h4");
      var name = title ? title.textContent.replace(/\s+/g, " ").trim() : "";
      var col = card.parentElement;
      return { card: card, col: col, name: name, words: words(name.replace(/([a-z])\[/gi, "$1 [")) };
    });
    var vocabulary = [];
    items.forEach(function (it) {
      it.words.forEach(function (w) {
        if (!/^\d/.test(w) && vocabulary.indexOf(w) === -1) vocabulary.push(w);
      });
    });

    var grid = cards[0].closest(".row");
    var host = grid && grid.parentElement;
    if (!host) return;

    var box = document.createElement("div");
    box.className = "satvik-search";
    box.innerHTML =
      '<form role="search" action="/shop.html" method="get">' +
      '<label for="satvik-q" class="visually-hidden">Search products</label>' +
      '<input id="satvik-q" name="q" type="search" placeholder="Search milk, ghee, paneer, curd…" autocomplete="off">' +
      '<button type="submit">Search</button></form>' +
      '<div class="status" aria-live="polite"></div>';
    host.insertBefore(box, grid);

    var form = box.querySelector("form");
    var input = box.querySelector("input");
    var status = box.querySelector(".status");

    function suggest(query) {
      var best = null, bestScore = 99;
      var parts = words(query);
      var fixed = parts.map(function (part) {
        part = canon(part);
        var pick = part, pickScore = 99;
        vocabulary.forEach(function (w) {
          var d = distance(part, w);
          var limit = part.length > 5 ? 2 : 1;
          if (d <= limit && d < pickScore) {
            pick = w;
            pickScore = d;
          }
        });
        if (pickScore < bestScore) bestScore = pickScore;
        return pick;
      });
      best = fixed.join(" ");
      return best !== norm(query) && bestScore < 99 ? best : null;
    }

    function chips(list) {
      return list
        .map(function (label) {
          return '<a class="chip" href="/shop.html?q=' + encodeURIComponent(label) + '" data-q="' + label + '">' + label + "</a>";
        })
        .join("");
    }

    function escapeHtml(value) {
      return String(value).replace(/[&<>"']/g, function (c) {
        return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
      });
    }

    function run(query, push) {
      query = String(query || "").trim();
      input.value = query;
      var parts = words(query);
      var shown = 0;
      items.forEach(function (it) {
        var ok = !parts.length || parts.every(function (p) {
          return wordMatches(p, it.words);
        });
        it.col.hidden = !ok;
        if (ok) shown++;
      });
      if (push && window.history && history.replaceState) {
        var url = query ? "/shop.html?q=" + encodeURIComponent(query) : "/shop.html";
        history.replaceState(null, "", url);
      }
      if (!parts.length) {
        status.innerHTML = "";
        return;
      }
      if (shown) {
        status.innerHTML =
          "Showing " + shown + (shown === 1 ? " product" : " products") + " for “" + escapeHtml(query) + "”. " +
          '<a href="/shop.html" data-clear="1">Show all products</a>';
        return;
      }
      var fix = suggest(query);
      status.innerHTML =
        '<div class="empty"><h2>No products match “' + escapeHtml(query) + "”</h2>" +
        (fix ? '<p>Did you mean <a href="/shop.html?q=' + encodeURIComponent(fix) + '" data-q="' + escapeHtml(fix) + '">' + escapeHtml(fix) + "</a>?</p>" : "") +
        "<p>Popular right now:</p>" + chips(POPULAR) +
        '<p style="margin-top:12px">Looking for something we don\'t list? <a href="https://wa.me/918200718103?text=' +
        encodeURIComponent("Hi Satvik, do you have " + query + "?") +
        '" target="_blank" rel="noopener">Ask us on WhatsApp</a> or <a href="/shop.html" data-clear="1">see all products</a>.</p></div>';
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      run(input.value, true);
    });
    input.addEventListener("input", function () {
      if (!input.value.trim()) run("", true);
    });
    status.addEventListener("click", function (e) {
      var link = e.target.closest("a[data-q], a[data-clear]");
      if (!link) return;
      e.preventDefault();
      run(link.getAttribute("data-q") || "", true);
      input.focus();
    });

    var params = new URLSearchParams(window.location.search);
    var start = params.get("q");
    if (start) run(start, false);
  }

  function boot() {
    addStyles();
    bindNetwork();
    wireMenuSearch();
    setupShopSearch();
  }

  window.SatvikStates = { showOffline: showOffline };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
