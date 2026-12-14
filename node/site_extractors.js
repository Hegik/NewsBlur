// Site-specific Mercury Parser extractors for this fork (Hegik/NewsBlur).
// Each entry tells Mercury where a site keeps its article body when the generic
// heuristics only find part of it. Loaded by original_text.coffee / original_text.js.
// Kept in its own file so syncing with upstream rarely conflicts.

module.exports = [
  {
    // WDR: generic extraction stops after the first paragraphs; the body is in article.article.
    // Checked 2026-12-14 on four articles: never shorter than before, often twice as long.
    domain: "www1.wdr.de",
    content: {
      selectors: ["article.article"],
      clean: [".mediaInfo", ".teaser", ".breadcrumb", "script", "noscript"],
    },
  },
];
