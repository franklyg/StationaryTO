/* GA4 Measurement ID. AdSense Auto ads load from index.html. */
const GA_MEASUREMENT_ID = "G-NK467TX2RP";

function track(name, params) {
  if (!GA_MEASUREMENT_ID || typeof gtag !== "function") return;
  gtag("event", name, params || {});
}

(function () {
  if (!/^G-[A-Z0-9]+$/.test(GA_MEASUREMENT_ID)) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag("consent", "default", {
    ad_storage: "granted",
    ad_user_data: "granted",
    ad_personalization: "granted",
    analytics_storage: "granted"
  });
  gtag("js", new Date());
  gtag("config", GA_MEASUREMENT_ID);
  const script = document.createElement("script");
  script.async = true;
  script.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_MEASUREMENT_ID;
  document.head.appendChild(script);
})();
