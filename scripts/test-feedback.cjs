// Run with Node, Playwright and Chrome after the site build. All traffic intercepted.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const release = require('../versions.json');

(async () => {
  const browser = await chromium.launch({channel: 'chrome'});
  try {
    const page = await browser.newPage({serviceWorkers: 'block'});
    page.setDefaultTimeout(3500);
    const origin = 'https://substratesolutions.co.uk';
    const posts = [];
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    let result;
    await page.route('**/*', async route => {
      const request = route.request();
      const url = new URL(request.url());
      if (url.origin === origin) {
        const file = url.pathname + (url.pathname.endsWith('/') ? 'index.html' : '');
        return route.fulfill({path: path.join(__dirname, '../docs', file)});
      }
      if (url.href !== 'https://substratewpf.somee.com/Feedback.ashx') return route.abort();
      posts.push(request.postDataJSON());
      if (!result) return route.abort();
      await new Promise(resolve => setTimeout(resolve, 150));
      return route.fulfill({status: result, json: {success: result === 201},
        headers: {'access-control-allow-origin': origin}});
    });
    const root = page.locator('.substrate-feedback');
    const button = root.locator('button');
    const comments = root.locator('textarea');
    const status = text => root.getByRole('status').filter({hasText: text}).waitFor();
    for (const [url, width, product, version] of [
      ['/kitten/', 1280, 'Kitten.V', release.published ? release.kitten : null],
      ['/substrate/', 360, 'Substrate', release.published ? release.substrate : null],
      ['/documentation/kitten/', 360, 'Kitten.V', release.published ? release.kitten : null],
      ['/documentation/commands/', 1280, 'Substrate', release.published ? release.substrate : null],
      ['/documentation/preview-2/', 360, 'Substrate', '0.1.0-preview.2'],
      ['/documentation/', 320, null, null]
    ]) {
      await page.setViewportSize({width, height: 820});
      await page.goto(origin + url + '?private=example#fragment');
      await button.waitFor();
      assert(await root.evaluate(el => el.scrollWidth <= el.clientWidth &&
        el.getBoundingClientRect().right <= innerWidth));
      await root.screenshot({path: '.build/' + url.split('/').filter(Boolean).join('-') + '.png'});
      const before = posts.length;
      await button.click();
      await status('Choose Yes');
      assert.equal(posts.length, before);
      const vote = width === 320 ? null : width === 360;
      if (vote !== null) {
        await page.keyboard.press('Space');
        if (!vote) await page.keyboard.press('ArrowRight');
        await page.keyboard.press('Tab');
        assert(await comments.evaluate(el => el === document.activeElement));
      }
      const message = vote === true ? null : 'Test';
      if (message) await comments.fill(message);
      if (!before) {
        for (const [code, text] of [[400,'check your feedback'],[429,'wait a minute'],[0,'connection'],[500,'Unable']]) {
          result = code;
          await button.click();
          await status(text);
          assert.equal(await comments.inputValue(), message);
        }
      }
      result = 201;
      const count = posts.length;
      await comments.focus();
      await page.keyboard.press('Tab');
      await page.keyboard.press('Enter');
      await status('Sending');
      assert(await button.isDisabled());
      await root.locator('form').evaluate(form => form.requestSubmit());
      await status('Thank you');
      assert.equal(posts.length, count + 1);
      assert.deepEqual(posts.at(-1), {Source:'Website', Category:'PageFeedback', Product:product,
        ProductVersion:version, Page:url, IsHelpful:vote, Message:message, Website:'', Email:null});
      console.log('PASS', url, width);
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
})();
