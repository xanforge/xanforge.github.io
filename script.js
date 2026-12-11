"use strict";
// Progressive enhancement only: the page is fully usable without JavaScript.
const year = document.getElementById("year");
if (year) year.textContent = String(new Date().getFullYear());
