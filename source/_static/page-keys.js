// Cmd+← / Cmd+→ go to the previous / next page (Sphinx's plain-arrow
// navigation_with_keys is off, because plain arrows step through photos in
// the lightbox). Listening in the capture phase and stopping the event keeps
// the lightbox from also treating Cmd+arrow as a photo step.
document.addEventListener(
  "keydown",
  (event) => {
    if (!event.metaKey || event.altKey || event.ctrlKey || event.shiftKey) return;
    if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
    const el = document.activeElement;
    if (el && (el.isContentEditable || ["INPUT", "TEXTAREA", "SELECT"].includes(el.tagName))) return;
    event.stopImmediatePropagation();
    const link = document.querySelector(
      event.key === "ArrowLeft" ? 'link[rel="prev"]' : 'link[rel="next"]'
    );
    if (link && link.href) {
      event.preventDefault();
      window.location.href = link.href;
    }
  },
  true
);
