/* BWM Illustrated web reader (WP-BWM-0039): arrow-key page turning and full-screen plates.
   Active only on pages that carry book navigation buttons. */
document.addEventListener("DOMContentLoaded", function () {
  var prev = document.querySelector("[data-book-prev]");
  var next = document.querySelector("[data-book-next]");
  var fsBtn = document.querySelector("[data-book-fullscreen]");
  if (!prev && !next && !fsBtn) { return; }
  function toggleFullScreen() {
    var fig = document.querySelector(".book-plate");
    if (!fig) { return; }
    if (document.fullscreenElement) { document.exitFullscreen(); }
    else if (fig.requestFullscreen) { fig.requestFullscreen(); }
  }
  if (fsBtn) { fsBtn.addEventListener("click", toggleFullScreen); }
  document.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) { return; }
    var tag = (e.target && e.target.tagName) || "";
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") { return; }
    if (e.key === "ArrowLeft" && prev) { window.location.href = prev.href; }
    else if (e.key === "ArrowRight" && next) { window.location.href = next.href; }
    else if (e.key === "f" || e.key === "F") { toggleFullScreen(); }
  });
});
