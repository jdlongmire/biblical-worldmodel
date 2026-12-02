/* BWM Illustrated web reader (WP-BWM-0039): arrow-key page turning; tapping or
   clicking the plate, or pressing F, opens it full screen. Active only on
   flip-book pages. */
document.addEventListener("DOMContentLoaded", function () {
  var prev = document.querySelector("[data-book-prev]");
  var next = document.querySelector("[data-book-next]");
  var fig = document.querySelector(".book-plate");
  if (!prev && !next && !fig) { return; }
  function toggleFullScreen() {
    if (!fig) { return; }
    if (document.fullscreenElement) { document.exitFullscreen(); }
    else if (fig.requestFullscreen) { fig.requestFullscreen(); }
  }
  if (fig) { fig.addEventListener("click", toggleFullScreen); }
  document.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) { return; }
    var tag = (e.target && e.target.tagName) || "";
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") { return; }
    if (e.key === "ArrowLeft" && prev) { window.location.href = prev.href; }
    else if (e.key === "ArrowRight" && next) { window.location.href = next.href; }
    else if (e.key === "f" || e.key === "F") { toggleFullScreen(); }
  });
});
