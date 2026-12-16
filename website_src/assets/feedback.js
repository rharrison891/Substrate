(() => {
  for (const root of document.querySelectorAll('.substrate-feedback')) {
    if (root.querySelector('form')) continue;
    root.innerHTML = `
      <form autocomplete="off">
        <fieldset>
          <legend>Was this page helpful?</legend>
          <label><input type="radio" name="helpful" value="yes"> Yes</label>
          <label><input type="radio" name="helpful" value="no"> No</label>
          <label>Comments (optional)
            <textarea rows="3" maxlength="4000"></textarea>
          </label>
          <small>We store your feedback and associated page and product information to improve our products and documentation. Please leave out personal details.</small>
          <button type="submit">Send feedback</button>
        </fieldset>
        <div role="status"></div>
      </form>`;
    const form = root.querySelector('form');
    const fields = form.querySelector('fieldset');
    const comments = form.querySelector('textarea');
    const status = form.querySelector('[role=status]');
    form.addEventListener('submit', async event => {
      event.preventDefault();
      if (fields.disabled) return;
      const choice = form.querySelector('input:checked');
      const message = comments.value.trim();
      if (!choice && !message) {
        status.textContent = 'Choose Yes or No, or write a comment.';
        form.querySelector('input').focus();
        return;
      }
      fields.disabled = true;
      status.textContent = 'Sending feedback…';
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), 15000);
      try {
        const response = await fetch('https://substratewpf.somee.com/Feedback.ashx', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          credentials: 'omit',
          referrerPolicy: 'no-referrer',
          signal: controller.signal,
          body: JSON.stringify({
            Source: 'Website', Category: 'PageFeedback',
            Product: root.dataset.product || null,
            ProductVersion: root.dataset.version || null,
            Page: location.pathname.slice(0, 500),
            IsHelpful: choice ? choice.value === 'yes' : null,
            Message: message || null, Email: null, Website: ''
          })
        });
        if (response.status === 201 && (await response.json()).success === true) {
          status.textContent = 'Thank you for your feedback.';
          fields.hidden = true;
          return;
        }
        status.textContent = response.status === 429
          ? 'Too many requests. Please wait a minute before trying again.'
          : response.status === 400 || response.status === 422
            ? 'Please check your feedback and try again.'
            : 'Unable to send feedback. Please try again later.';
      } catch {
        status.textContent = 'Could not confirm delivery. Check your connection and try again later.';
      } finally {
        clearTimeout(timer);
        fields.disabled = fields.hidden;
      }
    });
  }
})();
