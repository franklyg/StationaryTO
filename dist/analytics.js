/* Shared GA4 measurement. Only individual visitor guides load AdSense. */
const GA_MEASUREMENT_ID = "G-NK467TX2RP";

function track(name, params) {
  if (!GA_MEASUREMENT_ID || typeof gtag !== "function") return;
  gtag("event", name, params || {});
}

(function () {
  if (!/^G-[A-Z0-9]+$/.test(GA_MEASUREMENT_ID)) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  // EEA, UK and Switzerland. A certified CMP must collect and update consent.
  gtag("consent", "default", {
    region: [
      "AT", "BE", "BG", "CH", "CY", "CZ", "DE", "DK", "EE", "ES", "FI",
      "FR", "GB", "GR", "HR", "HU", "IE", "IS", "IT", "LI", "LT", "LU",
      "LV", "MT", "NL", "NO", "PL", "PT", "RO", "SE", "SI", "SK"
    ],
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
    analytics_storage: "denied"
  });
  gtag("js", new Date());
  gtag("config", GA_MEASUREMENT_ID);
  const script = document.createElement("script");
  script.async = true;
  script.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_MEASUREMENT_ID;
  document.head.appendChild(script);
})();
