---
layout: course
title: "Search"
kicker: "Find a term on any page"
meta: "Searches titles and page text in your browser; nothing is sent anywhere"
description: "Search every page of Foundations of Machine Olfaction for Robotics by title or text. The search runs in your browser and sends nothing anywhere."
---

<div class="site-search">
  <label for="search-box">Search the course</label>
  <input id="search-box" type="search" autocomplete="off" placeholder="for example: detection limit, surge, cell constant" data-index="{{ '/search.json' | relative_url }}">
  <p id="search-status" role="status" aria-live="polite"></p>
  <ol id="search-results"></ol>
</div>

<noscript>Search needs JavaScript. The <a href="{{ '/navigation.html' | relative_url }}">site map</a> lists every page.</noscript>

<script src="{{ '/assets/search.js' | relative_url }}" defer></script>
