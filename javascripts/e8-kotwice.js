/* Forward existing session links with a task fragment to its dedicated page. */
(function () {
  "use strict";
  function followTaskHash() {
    const hash = location.hash;
    const link = document.getElementById(hash.slice(1));
    if (link?.matches("a[data-e8-zadanie]")) {
      location.replace(link.href);
      return;
    }
    const archive = document.querySelector("[data-e8-archiwum]")?.dataset.e8Archiwum;
    if (!link && archive && /^#(?:instrukcja-arkusza|lista-lektur|(?:tekst|blok|zadania)-[a-z0-9-]+)$/.test(hash)) {
      location.replace(archive + hash);
    }
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", followTaskHash, {once: true});
  } else {
    followTaskHash();
  }
  window.addEventListener("hashchange", followTaskHash);
})();
