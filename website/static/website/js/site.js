/* Progressive enhancement. Content and navigation work without this script. */
(function () {
  'use strict';

  const toggle = document.querySelector('.menu-toggle');
  const navigation = document.querySelector('#site-navigation');
  const mobile = window.matchMedia('(max-width: 800px)');
  if (toggle && navigation) {
    document.documentElement.classList.add('menu-enabled');
    toggle.hidden = false;
    const closeMenu = function (restoreFocus) {
      navigation.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
      toggle.querySelector('.menu-label').textContent = 'Menu';
      if (restoreFocus) toggle.focus();
    };
    toggle.addEventListener('click', function () {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      navigation.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.querySelector('.menu-label').textContent = open ? 'Close' : 'Menu';
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') closeMenu(true);
    });
    document.addEventListener('click', function (event) {
      if (mobile.matches && !event.target.closest('.site-header')) closeMenu(false);
    });
    navigation.addEventListener('click', function (event) {
      if (event.target.closest('a')) closeMenu(false);
    });
    mobile.addEventListener('change', function () { closeMenu(false); });
  }

  const estimator = document.querySelector('[data-estimator]');
  if (estimator) {
    const input = estimator.querySelector('#team-size');
    const total = estimator.querySelector('#monthly-total');
    const note = estimator.querySelector('[data-estimate-note]');
    const link = estimator.querySelector('[data-estimate-link]');
    const rate = Number(estimator.dataset.rate);
    const minimum = Number(estimator.dataset.minimum);
    const format = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
    const update = function () {
      const users = input.valueAsNumber;
      const valid = Number.isInteger(users) && users >= 1 && users <= 500;
      input.setAttribute('aria-invalid', String(!valid));
      const url = new URL(link.href);
      if (!valid) {
        total.value = '—';
        note.textContent = 'Enter a whole number from 1 to 500. For larger teams, ask for a proposal.';
        url.searchParams.delete('users');
        link.href = url.toString();
        return;
      }
      total.value = format.format(Math.max(minimum, users * rate));
      note.textContent = users * rate < minimum
        ? 'The ' + format.format(minimum) + ' monthly minimum applies to this team size.'
        : users + ' supported ' + (users === 1 ? 'user' : 'users') + ' × ' + format.format(rate) + '/month. Licenses and extra work are separate.';
      url.searchParams.set('users', String(users));
      link.href = url.toString();
    };
    input.addEventListener('input', update);
    estimator.querySelectorAll('[data-step]').forEach(function (button) {
      button.hidden = false;
      button.addEventListener('click', function () {
        const current = Number.isInteger(input.valueAsNumber) ? input.valueAsNumber : 3;
        input.value = String(Math.max(1, Math.min(500, current + Number(button.dataset.step))));
        update();
      });
    });
    update();
  }
}());
