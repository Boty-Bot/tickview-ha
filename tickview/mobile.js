/* Home Assistant mobile controller; view state is local to this page. */
(function () {
  'use strict';
  var root = document.documentElement;
  var focus = true;
  function mobile() {
    var w = window.innerWidth;
    var h = window.innerHeight;
    var s = window.screen;
    var phone = /Android|iPhone|iPod|Mobile/i.test(navigator.userAgent);
    var smallTouchScreen = navigator.maxTouchPoints > 0 && s && Math.min(s.width, s.height) <= 760;
    return w <= 900 || (w <= 1100 && h <= 550) || phone || smallTouchScreen;
  }
  function apply() {
    root.setAttribute('data-ha-mobile', mobile() ? '1' : '0');
    root.setAttribute('data-ha-focus', focus ? '1' : '0');
    var button = document.querySelector('.ha-mobile-focus');
    if (button) button.setAttribute('aria-pressed', focus ? 'true' : 'false');
  }
  document.addEventListener('click', function (event) {
    var button = event.target instanceof Element && event.target.closest('.ha-mobile-focus');
    if (!button) return;
    event.preventDefault();
    focus = !focus;
    apply();
    // Give the chart's ResizeObserver and fallback resize handlers the new dimensions.
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { window.dispatchEvent(new Event('resize')); });
    });
  }, true);
  window.addEventListener('resize', apply);
  window.addEventListener('orientationchange', apply);
  document.addEventListener('DOMContentLoaded', apply);
  apply();
})();
