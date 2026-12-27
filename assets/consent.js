(function () {
  'use strict';
  // Google Analytics 4 Measurement ID. While this is empty, no banner shows and nothing is tracked.
  var GA_ID = 'G-GBHZ3RZ1QT';
  var KEY = 'analytics-consent';
  if (!GA_ID) return;

  function read() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) { /* choice lasts for this page only */ } }

  var loaded = false;
  function start() {
    window['ga-disable-' + GA_ID] = false;
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);
    document.head.appendChild(s);
  }
  function stop() {
    window['ga-disable-' + GA_ID] = true;
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name.indexOf('_ga') !== 0) return;
      document.cookie = name + '=; Max-Age=0; path=/';
      document.cookie = name + '=; Max-Age=0; path=/; domain=' + location.hostname;
    });
  }

  var settings = document.querySelector('.cookie-settings');
  var banner = null;
  function show(moveFocus) {
    if (!banner) {
      banner = document.createElement('section');
      banner.className = 'consent';
      banner.setAttribute('aria-label', 'Cookie choice');
      banner.innerHTML = '<p>May I use Google Analytics cookies to see how this website is used? They stay off unless you accept. <a href="/privacy.html">Privacy note</a></p>' +
        '<div><button type="button" data-choice="granted">Accept</button><button type="button" data-choice="denied">Reject</button></div>';
      banner.addEventListener('click', function (e) {
        var choice = e.target.getAttribute('data-choice');
        if (!choice) return;
        save(choice);
        if (choice === 'granted') start(); else stop();
        banner.remove();
        banner = null;
        if (moveFocus && settings) settings.focus();
      });
      document.body.insertBefore(banner, document.body.firstChild.nextSibling);
    }
    if (moveFocus) banner.querySelector('button').focus();
  }

  if (settings) {
    settings.hidden = false;
    settings.addEventListener('click', function () { show(true); });
  }
  var choice = read();
  if (choice === 'granted') start();
  else if (choice !== 'denied') show(false);
})();
