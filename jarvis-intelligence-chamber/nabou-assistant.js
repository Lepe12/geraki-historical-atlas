"use strict";
/* «Φωνή» in NABOU opens Ερμής. The old N7 voice assistant is retired: the one voice is Ερμής
   (Ζηνοβία in the Humanoid). Inside Ερμής, tools/n7/atlas-map-link.js already takes the event
   and shows the Humanoid; on the public site the Humanoid opens in a new tab. */
(() => {
  document.addEventListener("n7:open-voice", () => {
    window.open("https://hermes.piratecartography.com/ermis/#humanoid", "_blank", "noopener");
  });
})();
