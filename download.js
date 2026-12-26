// Forge Browser APK download: the APK is hosted in this site as base64 text
// in downloads/forge-browser.apk.b64.part001..160 and reassembled here into a
// real .apk file. To update the APK, replace all 160 parts together.
(function () {
  var PARTS = 160;
  function setStatus(msg) {
    document.querySelectorAll("[data-download-status]").forEach(function (el) {
      el.textContent = msg;
    });
  }
  async function downloadForge(btn) {
    var original = btn.textContent;
    btn.disabled = true;
    try {
      var chunks = [];
      for (var p = 1; p <= PARTS; p++) {
        btn.textContent = "Downloading… " + Math.round((p - 1) / PARTS * 100) + "%";
        setStatus("Downloading Forge Browser (5.7 MB), part " + p + " of " + PARTS + "… keep this page open.");
        var name = "downloads/forge-browser.apk.b64.part" + String(p).padStart(3, "0");
        var res = await fetch(name);
        if (!res.ok) res = await fetch("https://xanforge.github.io/" + name);
        if (!res.ok) throw new Error("HTTP " + res.status + " on part " + p);
        chunks.push((await res.text()).replace(/\s+/g, ""));
      }
      btn.textContent = "Preparing file…";
      var bin = atob(chunks.join(""));
      var bytes = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      var blob = new Blob([bytes], { type: "application/vnd.android.package-archive" });
      var url = URL.createObjectURL(blob);
      var a = document.createElement("a");
      a.href = url;
      a.download = "forge-browser.apk";
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 60000);
      btn.textContent = "Download started ✓";
      setStatus("Download started. Open forge-browser.apk from your downloads to install. If Android asks, allow installs from your browser for this one file.");
    } catch (e) {
      btn.textContent = original;
      setStatus("Download failed (" + e.message + "). Check your connection and tap Download again.");
    } finally {
      btn.disabled = false;
    }
  }
  document.querySelectorAll("[data-forge-download]").forEach(function (btn) {
    btn.addEventListener("click", function () { downloadForge(btn); });
  });
})();
