/* Google Analytics skeleton.
   Paste a GA4 Measurement ID to start sending data. Example: "G-ABC123XYZ"
   While this is empty, the Google script is not loaded and nothing is sent. */
const GA_MEASUREMENT_ID = "";

function track(name, params) {
  if (!GA_MEASUREMENT_ID || typeof gtag !== "function") return;
  gtag("event", name, params || {});
}

(function () {
  if (!/^G-[A-Z0-9]+$/.test(GA_MEASUREMENT_ID)) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag("consent", "default", {
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
    analytics_storage: "granted"
  });
  gtag("js", new Date());
  gtag("config", GA_MEASUREMENT_ID);
  const script = document.createElement("script");
  script.async = true;
  script.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_MEASUREMENT_ID;
  document.head.appendChild(script);
})();
